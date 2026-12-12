import unittest
from unittest.mock import AsyncMock, Mock, patch

import discord

from cogs import wow_signup as ws
from cogs.guild_registry import (
    OWNER_ID,
    SHADOW_BACKUP_GUILD_ID,
    SHADOW_MAIN_GUILD_ID,
    has_sensational_shadow,
    role_id,
)

GUILDS = (SHADOW_MAIN_GUILD_ID, SHADOW_BACKUP_GUILD_ID)
MSG_ID = "777"

# Written out by hand from the WoW: Forever class list, not derived from the cog.
FOREVER_TREES = {
    "Druid": {"Balance", "Feral", "Restoration"},
    "Hunter": {"Beast Mastery", "Marksmanship", "Survival"},
    "Mage": {"Arcane", "Fire", "Frost"},
    "Paladin": {"Holy", "Protection", "Retribution"},
    "Priest": {"Discipline", "Holy", "Shadow"},
    "Rogue": {"Assassination", "Combat", "Subtlety"},
    "Shaman": {"Elemental", "Enhancement", "Restoration"},
    "Warlock": {"Affliction", "Demonology", "Destruction"},
    "Warrior": {"Arms", "Fury", "Protection"},
}


def make_event(key="barrow_deeps"):
    return {
        "guild_id": SHADOW_MAIN_GUILD_ID,
        "channel_id": 55,
        "event": key,
        "time": "<t:1765600000:F>",
        "note": None,
        "signups": {},
        "absent": [],
    }


def uid(index):
    return str(100000000000000000 + index)


def fill(event, count, choices=None):
    choices = choices or list(ws.SPEC_ROLE)
    for index in range(count):
        cls, spec = choices[index % len(choices)]
        ws.sign_up(event, uid(index), cls, spec)


def member(guild_id, role_ids, user_id=999):
    user = Mock(spec=discord.Member)
    user.id = user_id
    user.guild = Mock()
    user.guild.id = guild_id
    user.roles = [Mock(id=rid) for rid in role_ids]
    return user


def leader(guild_id):
    return member(guild_id, [role_id(guild_id, "sensational_shadow")])


class ClassTableTests(unittest.TestCase):
    def test_every_forever_class_and_spec_is_offered(self):
        offered = {
            cls: {spec.split(" (")[0] for spec, _role in specs}
            for cls, (_emoji, specs) in ws.CLASSES.items()
        }
        self.assertEqual(offered, FOREVER_TREES)
        self.assertEqual(len(ws.SPEC_ROLE), 28)  # 27 specs, Feral once per form

    def test_roles_are_valid_and_feral_covers_both(self):
        role_keys = {key for key, _emoji, _title in ws.ROLES}
        self.assertTrue(set(ws.SPEC_ROLE.values()) <= role_keys)
        self.assertEqual(ws.SPEC_ROLE[("Druid", "Feral (Bear)")], "tank")
        self.assertEqual(ws.SPEC_ROLE[("Druid", "Feral (Cat)")], "melee")
        tanks = {pair for pair, role in ws.SPEC_ROLE.items() if role == "tank"}
        self.assertEqual(
            tanks,
            {("Druid", "Feral (Bear)"), ("Paladin", "Protection"), ("Warrior", "Protection")},
        )
        healers = {pair for pair, role in ws.SPEC_ROLE.items() if role == "healer"}
        self.assertEqual(len(healers), 5)

    def test_specs_fit_one_button_row_and_events_match_the_game(self):
        for _emoji, specs in ws.CLASSES.values():
            self.assertLessEqual(len(specs), 5)
        sizes = {name: (kind, size) for name, kind, size in ws.EVENTS.values()}
        self.assertEqual(sizes, {
            "Barrow Deeps": ("Raid", 10),
            "Hyjal Summit": ("Raid", 20),
            "Onyxia's Lair": ("Raid", 40),
            "Warsong Gulch": ("Battleground", 10),
            "Arathi Basin": ("Battleground", 15),
            "Darkspear Islands": ("Battleground", 15),
            "Alterac Valley": ("Battleground", 40),
        })
        self.assertEqual(len(ws.EVENT_CHOICES), 7)


class EmbedTests(unittest.TestCase):
    def assert_within_limits(self, embed):
        self.assertLessEqual(len(embed), 6000)
        self.assertLessEqual(len(embed.fields), 25)
        for field in embed.fields:
            self.assertLessEqual(len(field.value), 1024)
            self.assertLessEqual(len(field.name), 256)

    def test_full_forty_player_raid_lists_everyone(self):
        event = make_event("onyxias_lair")
        fill(event, 40)
        embed = ws.build_signup_embed(event)
        self.assert_within_limits(embed)
        blob = "\n".join(field.value for field in embed.fields)
        for index in range(40):
            self.assertIn(f"<@{uid(index)}>", blob)
        self.assertIn("40/40", embed.footer.text)
        headings = list(dict.fromkeys(field.name.split(" (")[0] for field in embed.fields))
        self.assertEqual(headings, ["🛡️ Tanks", "💚 Healers", "⚔️ Melee DPS", "🏹 Ranged DPS"])

    def test_one_role_larger_than_a_field_is_split(self):
        event = make_event("alterac_valley")
        fill(event, 40, choices=[("Hunter", "Beast Mastery")])
        embed = ws.build_signup_embed(event)
        self.assert_within_limits(embed)
        self.assertGreater(len(embed.fields), 1)
        self.assertTrue(embed.fields[1].name.endswith("(cont.)"))
        blob = "\n".join(field.value for field in embed.fields)
        self.assertEqual(blob.count("<@"), 40)

    def test_flood_of_signups_still_fits_and_says_what_is_hidden(self):
        event = make_event("alterac_valley")
        fill(event, 400)
        for index in range(400, 500):
            ws.mark_absent(event, uid(index))
        embed = ws.build_signup_embed(event)
        self.assert_within_limits(embed)
        self.assertTrue(any("more not shown" in field.value for field in embed.fields))

    def test_note_and_closed_state_are_shown(self):
        event = make_event()
        event["note"] = "Bring fire resist"
        self.assertIn("Bring fire resist", ws.build_signup_embed(event).description)
        self.assertIn("Signups are closed.", ws.build_signup_embed(event, closed=True).description)
        self.assertEqual(ws.build_signup_embed(event).color.value, 0x2B0B35)


class RosterLogicTests(unittest.TestCase):
    def test_absent_and_remove_move_a_member(self):
        event = make_event()
        ws.sign_up(event, "1", "Priest", "Holy")
        ws.mark_absent(event, "1")
        self.assertEqual((event["signups"], event["absent"]), ({}, ["1"]))
        ws.mark_absent(event, "1")
        self.assertEqual(event["absent"], ["1"])
        ws.sign_up(event, "1", "Priest", "Shadow")
        self.assertEqual(event["signups"], {"1": {"class": "Priest", "spec": "Shadow"}})
        self.assertEqual(event["absent"], [])
        self.assertTrue(ws.remove_member(event, "1"))
        self.assertFalse(ws.remove_member(event, "1"))
        ws.mark_absent(event, "2")
        self.assertTrue(ws.remove_member(event, "2"))
        self.assertEqual((event["signups"], event["absent"]), ({}, []))

    def test_changing_spec_keeps_the_signup_position(self):
        event = make_event()
        fill(event, 3)
        ws.sign_up(event, uid(0), "Mage", "Frost")
        self.assertEqual(list(event["signups"]), [uid(0), uid(1), uid(2)])

    def test_preselection_takes_the_earliest_signups_up_to_the_event_size(self):
        event = make_event("barrow_deeps")
        fill(event, 14)
        picked = ws.preselect(event, ws.build_pools(event), 10)
        self.assertEqual(picked, {uid(index) for index in range(10)})

    def test_preselection_only_uses_people_the_dropdowns_list(self):
        event = make_event("alterac_valley")
        fill(event, 30, choices=[("Rogue", "Combat")])
        for index in range(30, 35):
            ws.sign_up(event, uid(index), "Priest", "Holy")
        pools = ws.build_pools(event)
        self.assertEqual(len(pools["melee"]), ws.SELECT_MAX)
        picked = ws.preselect(event, pools, 40)
        self.assertEqual(len(picked), 30)  # 25 listed rogues + 5 healers
        self.assertNotIn(uid(29), picked)

    def test_final_roster_embed_counts_only_the_chosen(self):
        event = make_event("barrow_deeps")
        fill(event, 14)
        embed = ws.build_roster_embed(event, {uid(0), uid(1), uid(2)}, final=True)
        self.assertIn("final roster", embed.title)
        self.assertEqual(embed.footer.text, "Selected: 3/10")
        blob = "\n".join(field.value for field in embed.fields)
        self.assertEqual(blob.count("<@"), 3)


class GateTests(unittest.TestCase):
    def test_only_the_role_and_the_owner_pass_on_both_guilds(self):
        for guild_id in GUILDS:
            with self.subTest(guild=guild_id):
                self.assertTrue(role_id(guild_id, "sensational_shadow"))
                self.assertTrue(role_id(guild_id, "wow"))
                self.assertTrue(has_sensational_shadow(leader(guild_id), guild_id))
                others = [
                    role_id(guild_id, "member"),
                    role_id(guild_id, "admin_shadow"),
                    role_id(guild_id, "wow"),
                ]
                self.assertFalse(has_sensational_shadow(member(guild_id, others), guild_id))
                self.assertTrue(has_sensational_shadow(member(guild_id, [], OWNER_ID), guild_id))

    def test_a_role_id_from_the_other_guild_does_not_pass(self):
        main_role = role_id(SHADOW_MAIN_GUILD_ID, "sensational_shadow")
        outsider = member(SHADOW_BACKUP_GUILD_ID, [main_role])
        self.assertFalse(has_sensational_shadow(outsider, SHADOW_BACKUP_GUILD_ID))


class DiscordFlowTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.event = make_event()
        for target, kwargs in (
            ("_save_events", {}),
            ("FLASH_SECONDS", {"new": 0}),
            ("ephemeral_flash", {"new": AsyncMock()}),
            ("ephemeral_flash_followup", {"new": AsyncMock()}),
        ):
            patcher = patch.object(ws, target, **kwargs)
            patcher.start()
            self.addCleanup(patcher.stop)
        store = patch.dict(ws._events, {MSG_ID: self.event}, clear=True)
        store.start()
        self.addCleanup(store.stop)

        self.partial = Mock()
        self.partial.edit = AsyncMock()
        self.channel = Mock()
        self.channel.id = 55
        self.channel.get_partial_message = Mock(return_value=self.partial)
        self.channel.send = AsyncMock(return_value=Mock(id=888))

    def interaction(self, user):
        inter = Mock()
        inter.user = user
        inter.guild_id = user.guild.id
        inter.guild.get_member = Mock(return_value=None)
        inter.message.id = int(MSG_ID)
        inter.client.get_channel = Mock(return_value=self.channel)
        inter.response.defer = AsyncMock()
        inter.response.send_message = AsyncMock()
        inter.response.edit_message = AsyncMock()
        inter.followup.send = AsyncMock()
        inter.edit_original_response = AsyncMock()
        inter.delete_original_response = AsyncMock()
        return inter

    async def run_command(self, guild_id, author):
        ctx = Mock()
        ctx.guild.id = guild_id
        ctx.author = author
        ctx.channel = self.channel
        ctx.defer = AsyncMock()
        ctx.respond = AsyncMock()
        ctx.followup.send = AsyncMock()
        cog = ws.WowSignupCog.__new__(ws.WowSignupCog)
        await ws.WowSignupCog.wow_signup.callback(cog, ctx, "hyjal_summit", "<t:1765600000:F>", None)
        return ctx

    async def test_command_posts_in_this_channel_and_pings_the_wow_role(self):
        for guild_id in GUILDS:
            with self.subTest(guild=guild_id):
                self.channel.send.reset_mock()
                await self.run_command(guild_id, leader(guild_id))
                sent = self.channel.send.await_args.kwargs
                wow = role_id(guild_id, "wow")
                self.assertTrue(sent["content"].startswith(f"<@&{wow}> "))
                self.assertEqual([role.id for role in sent["allowed_mentions"].roles], [wow])
                self.assertFalse(sent["allowed_mentions"].everyone)
                self.assertIsInstance(sent["view"], ws.WowSignupView)
                self.assertIn("Hyjal Summit", sent["embed"].title)
                saved = ws._events["888"]
                self.assertEqual((saved["event"], saved["channel_id"], saved["guild_id"]),
                                 ("hyjal_summit", 55, guild_id))

    async def test_command_refuses_everyone_without_the_role(self):
        for guild_id in GUILDS:
            with self.subTest(guild=guild_id):
                plain = member(guild_id, [role_id(guild_id, "member"), role_id(guild_id, "admin_shadow")])
                ctx = await self.run_command(guild_id, plain)
                self.channel.send.assert_not_awaited()
                self.assertTrue(ctx.respond.await_args.kwargs["ephemeral"])
                self.assertNotIn("888", ws._events)

    async def test_signup_message_has_the_expected_controls(self):
        view = ws.WowSignupView()
        self.assertEqual(
            {item.custom_id for item in view.children},
            {"wow_signup_class", "wow_signup_absent", "wow_signup_leave",
             "wow_signup_roster", "wow_signup_clear", "wow_signup_close"},
        )
        self.assertIsNone(view.timeout)
        select = next(item for item in view.children if item.custom_id == "wow_signup_class")
        self.assertEqual([option.label for option in select.options], list(ws.CLASSES))
        picker = ws.SpecPicker(MSG_ID, "Druid")
        self.assertEqual(
            [item.label for item in picker.children],
            ["Balance", "Feral (Bear)", "Feral (Cat)", "Restoration"],
        )

    async def test_picking_a_spec_signs_up_and_redraws_the_message(self):
        inter = self.interaction(member(SHADOW_MAIN_GUILD_ID, [], 42))
        await ws.SpecButton(MSG_ID, "Priest", "Holy").callback(inter)
        self.assertEqual(self.event["signups"], {"42": {"class": "Priest", "spec": "Holy"}})
        self.channel.get_partial_message.assert_called_once_with(int(MSG_ID))
        embed = self.partial.edit.await_args.kwargs["embed"]
        self.assertIn("<@42> — Holy Priest", embed.fields[0].value)
        self.assertIn("Signed up as", inter.edit_original_response.await_args.kwargs["content"])
        inter.delete_original_response.assert_awaited_once()

    async def test_deleted_signup_message_is_dropped_and_reported(self):
        self.partial.edit.side_effect = discord.NotFound(Mock(status=404, reason="Not Found"), "gone")
        inter = self.interaction(member(SHADOW_MAIN_GUILD_ID, [], 42))
        await ws.SpecButton(MSG_ID, "Priest", "Holy").callback(inter)
        self.assertNotIn(MSG_ID, ws._events)
        self.assertIn("no longer exists", inter.edit_original_response.await_args.kwargs["content"])
        inter.delete_original_response.assert_not_awaited()

    async def test_not_attending_and_remove_me_buttons(self):
        view = ws.WowSignupView()
        inter = self.interaction(member(SHADOW_MAIN_GUILD_ID, [], 42))
        ws.sign_up(self.event, "42", "Mage", "Fire")
        await view.absent.callback(inter)
        self.assertEqual((self.event["signups"], self.event["absent"]), ({}, ["42"]))
        self.partial.edit.assert_awaited_once()

        await view.leave.callback(inter)
        self.assertEqual(self.event["absent"], [])

        stranger = self.interaction(member(SHADOW_MAIN_GUILD_ID, [], 43))
        await view.leave.callback(stranger)
        self.assertIn("aren't on this signup", stranger.response.send_message.await_args.args[0])
        stranger.response.defer.assert_not_awaited()

    async def test_leader_buttons_refuse_members_without_the_role(self):
        fill(self.event, 3)
        view = ws.WowSignupView()
        for guild_id in GUILDS:
            for button in (view.roster, view.clear, view.close):
                with self.subTest(guild=guild_id, button=button.custom_id):
                    plain = member(guild_id, [role_id(guild_id, "member"), role_id(guild_id, "admin_shadow")])
                    inter = self.interaction(plain)
                    await button.callback(inter)
                    call = inter.response.send_message.await_args
                    self.assertIn("Only", call.args[0])
                    self.assertTrue(call.kwargs["ephemeral"])
                    self.assertNotIn("view", call.kwargs)
        self.assertEqual(len(self.event["signups"]), 3)

    async def test_roster_draft_publish_enforces_the_event_size(self):
        fill(self.event, 12)
        view = ws.WowSignupView()
        inter = self.interaction(leader(SHADOW_MAIN_GUILD_ID))
        await view.roster.callback(inter)
        draft = inter.response.send_message.await_args.kwargs["view"]
        self.assertIsInstance(draft, ws.RosterView)
        self.assertEqual(len(draft.chosen), 10)
        self.assertEqual(len(draft.children), 5)

        draft.chosen = set(self.event["signups"])
        over = self.interaction(leader(SHADOW_MAIN_GUILD_ID))
        await draft._publish(over)
        self.assertIn("Drop 2", over.response.send_message.await_args.args[0])
        self.channel.send.assert_not_awaited()

        draft.chosen = {uid(index) for index in range(10)}
        ok = self.interaction(leader(SHADOW_MAIN_GUILD_ID))
        await draft._publish(ok)
        sent = self.channel.send.await_args.kwargs
        self.assertEqual(sent["content"].count("<@"), 10)
        self.assertEqual(sent["embed"].footer.text, "Selected: 10/10")
        self.assertFalse(sent["allowed_mentions"].roles)

    async def test_clear_and_close_after_confirmation(self):
        fill(self.event, 5)
        ws.mark_absent(self.event, "9")
        inter = self.interaction(leader(SHADOW_MAIN_GUILD_ID))
        await ws._clear_confirmed(inter, event_id=MSG_ID)
        self.assertEqual((self.event["signups"], self.event["absent"]), ({}, []))
        self.assertIn(MSG_ID, ws._events)

        await ws._close_confirmed(inter, event_id=MSG_ID)
        self.assertNotIn(MSG_ID, ws._events)
        closing = self.partial.edit.await_args.kwargs
        self.assertIsNone(closing["view"])
        self.assertIn("Signups are closed.", closing["embed"].description)

        late = self.interaction(member(SHADOW_MAIN_GUILD_ID, [], 42))
        await ws.WowSignupView().absent.callback(late)
        self.assertEqual(late.response.send_message.await_args.args[0], ws.CLOSED_TEXT)


if __name__ == "__main__":
    unittest.main()
