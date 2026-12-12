# cogs/wow_signup.py — WoW: Forever raid and battleground signups
import asyncio
import json
import logging
from functools import partial
from typing import Any, Awaitable, Callable

import discord
from discord import ButtonStyle, Interaction, Option, OptionChoice, SelectOption
from discord.ext import commands
from discord.ui import Button, Select, View

from cogs.game_roles import FLASH_SECONDS, ephemeral_flash, ephemeral_flash_followup
from cogs.guild_registry import (
    PERSIST_ROOT,
    REGISTERED_GUILD_IDS,
    has_sensational_shadow,
    is_registered_guild,
    role_id,
)
from cogs.utils import safe_reply

logger = logging.getLogger("ShadowSyn.WowSignup")

# --- CONSTANTS ---
THEME_PRIMARY  = 0x2B0B35
STORE_PATH     = PERSIST_ROOT / "wow_signups.json"
FIELD_LIMIT    = 1024   # Discord's cap on one embed field value
EMBED_BUDGET   = 5000   # Discord caps a whole embed at 6000 characters
SELECT_MAX     = 25     # Discord's cap on options in one dropdown
PICKER_TTL_SEC = 120
ROSTER_TTL_SEC = 900
CLOSED_TEXT    = "❌ This signup is closed."

# key -> (name, kind, players)
EVENTS: dict[str, tuple[str, str, int]] = {
    "barrow_deeps":      ("Barrow Deeps", "Raid", 10),
    "hyjal_summit":      ("Hyjal Summit", "Raid", 20),
    "onyxias_lair":      ("Onyxia's Lair", "Raid", 40),
    "warsong_gulch":     ("Warsong Gulch", "Battleground", 10),
    "arathi_basin":      ("Arathi Basin", "Battleground", 15),
    "darkspear_islands": ("Darkspear Islands", "Battleground", 15),
    "alterac_valley":    ("Alterac Valley", "Battleground", 40),
}
EVENT_CHOICES = [
    OptionChoice(name=f"{kind}: {name} ({size})", value=key)
    for key, (name, kind, size) in EVENTS.items()
]

# (key, emoji, heading) in the order the roster shows them
ROLES = (
    ("tank",   "🛡️", "Tanks"),
    ("healer", "💚", "Healers"),
    ("melee",  "⚔️", "Melee DPS"),
    ("ranged", "🏹", "Ranged DPS"),
)

# class -> (emoji, ((spec, role), ...)). Feral is one talent tree that tanks
# as a bear and deals damage as a cat, so it is listed once per form.
CLASSES: dict[str, tuple[str, tuple[tuple[str, str], ...]]] = {
    "Druid": ("🐻", (
        ("Balance", "ranged"), ("Feral (Bear)", "tank"),
        ("Feral (Cat)", "melee"), ("Restoration", "healer"),
    )),
    "Hunter": ("🏹", (
        ("Beast Mastery", "ranged"), ("Marksmanship", "ranged"), ("Survival", "melee"),
    )),
    "Mage": ("❄️", (
        ("Arcane", "ranged"), ("Fire", "ranged"), ("Frost", "ranged"),
    )),
    "Paladin": ("🔨", (
        ("Holy", "healer"), ("Protection", "tank"), ("Retribution", "melee"),
    )),
    "Priest": ("✨", (
        ("Discipline", "healer"), ("Holy", "healer"), ("Shadow", "ranged"),
    )),
    "Rogue": ("🗡️", (
        ("Assassination", "melee"), ("Combat", "melee"), ("Subtlety", "melee"),
    )),
    "Shaman": ("⚡", (
        ("Elemental", "ranged"), ("Enhancement", "melee"), ("Restoration", "healer"),
    )),
    "Warlock": ("🔮", (
        ("Affliction", "ranged"), ("Demonology", "ranged"), ("Destruction", "ranged"),
    )),
    "Warrior": ("⚔️", (
        ("Arms", "melee"), ("Fury", "melee"), ("Protection", "tank"),
    )),
}
SPEC_ROLE: dict[tuple[str, str], str] = {
    (cls, spec): role
    for cls, (_emoji, specs) in CLASSES.items()
    for spec, role in specs
}

# --- PERSISTENCE ---
# message id (str) -> {guild_id, channel_id, event, time, note,
#                      signups: {user id: {class, spec}}, absent: [user id]}
# "signups" keeps signup order, which is the order the roster is offered in.
_events: dict[str, dict[str, Any]] = {}


def _load_events() -> dict[str, dict[str, Any]]:
    if not STORE_PATH.exists():
        return {}
    try:
        data = json.loads(STORE_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception as exc:
        logger.error("WoW signup: could not load %s — starting empty: %s", STORE_PATH.name, exc)
        return {}


def _save_events() -> None:
    try:
        tmp_path = STORE_PATH.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(_events, indent=2), encoding="utf-8")
        tmp_path.replace(STORE_PATH)
    except Exception as exc:
        logger.error("WoW signup: could not save %s: %s", STORE_PATH.name, exc)


# --- ROSTER LOGIC ---
def sign_up(event: dict[str, Any], uid: str, cls: str, spec: str) -> None:
    if uid in event["absent"]:
        event["absent"].remove(uid)
    event["signups"][uid] = {"class": cls, "spec": spec}


def mark_absent(event: dict[str, Any], uid: str) -> None:
    event["signups"].pop(uid, None)
    if uid not in event["absent"]:
        event["absent"].append(uid)


def remove_member(event: dict[str, Any], uid: str) -> bool:
    found = event["signups"].pop(uid, None) is not None
    if uid in event["absent"]:
        event["absent"].remove(uid)
        found = True
    return found


def role_entries(event: dict[str, Any], only: set[str] | None = None) -> dict[str, list[tuple[str, str]]]:
    """Signups in signup order, grouped by role, as (user id, "Spec Class")."""
    groups: dict[str, list[tuple[str, str]]] = {key: [] for key, _emoji, _title in ROLES}
    for uid, entry in event["signups"].items():
        role = SPEC_ROLE.get((entry["class"], entry["spec"]))
        if role and (only is None or uid in only):
            groups[role].append((uid, f"{entry['spec']} {entry['class']}"))
    return groups


def build_pools(event: dict[str, Any]) -> dict[str, list[tuple[str, str]]]:
    """What the roster dropdowns can offer: the first SELECT_MAX signups per role."""
    return {key: group[:SELECT_MAX] for key, group in role_entries(event).items()}


def preselect(event: dict[str, Any], pools: dict[str, list[tuple[str, str]]], size: int) -> set[str]:
    """The earliest signups that the dropdowns list, up to the event size."""
    listed = {uid for pool in pools.values() for uid, _label in pool}
    return set([uid for uid in event["signups"] if uid in listed][:size])


# --- EMBEDS ---
def _chunk(lines: list[str], limit: int = FIELD_LIMIT) -> list[str]:
    chunks: list[str] = []
    current = ""
    for line in lines:
        candidate = f"{current}\n{line}" if current else line
        if current and len(candidate) > limit:
            chunks.append(current)
            current = line
        else:
            current = candidate
    if current:
        chunks.append(current)
    return chunks


def _add_group(embed: discord.Embed, name: str, lines: list[str]) -> None:
    """Add lines as one or more fields; once the embed is full, say how many are left out."""
    shown = 0
    for index, chunk in enumerate(_chunk(lines)):
        if len(embed) + len(name) + len(chunk) > EMBED_BUDGET:
            embed.add_field(name=name, value=f"…and {len(lines) - shown} more not shown.", inline=False)
            return
        embed.add_field(name=name if index == 0 else f"{name} (cont.)", value=chunk, inline=False)
        shown += chunk.count("\n") + 1


def _add_role_groups(embed: discord.Embed, groups: dict[str, list[tuple[str, str]]]) -> None:
    for key, emoji, title in ROLES:
        if groups[key]:
            _add_group(
                embed,
                f"{emoji} {title} ({len(groups[key])})",
                [f"<@{uid}> — {label}" for uid, label in groups[key]],
            )


def build_signup_embed(event: dict[str, Any], *, closed: bool = False) -> discord.Embed:
    name, kind, size = EVENTS[event["event"]]
    lines = [f"**When:** {event['time']}"]
    if event.get("note"):
        lines.append(event["note"])
    lines.append("Signups are closed." if closed else "Pick your class below, then your spec.")

    embed = discord.Embed(
        title=f"{name} — {kind} signup",
        description="\n".join(lines),
        color=THEME_PRIMARY,
    )
    embed.set_author(name="WoW: Forever")
    embed.set_footer(
        text=f"Signed up: {len(event['signups'])}/{size} · Not attending: {len(event['absent'])}"
    )
    _add_role_groups(embed, role_entries(event))
    if event["absent"]:
        _add_group(
            embed,
            f"❌ Not attending ({len(event['absent'])})",
            [f"<@{uid}>" for uid in event["absent"]],
        )
    return embed


def build_roster_embed(event: dict[str, Any], chosen: set[str], *, final: bool) -> discord.Embed:
    name, _kind, size = EVENTS[event["event"]]
    groups = role_entries(event, only=chosen)
    total = sum(len(group) for group in groups.values())
    embed = discord.Embed(
        title=f"{name} — {'final roster' if final else 'roster draft'}",
        description=f"**When:** {event['time']}",
        color=THEME_PRIMARY,
    )
    embed.set_author(name="WoW: Forever")
    embed.set_footer(text=f"Selected: {total}/{size}")
    _add_role_groups(embed, groups)
    return embed


# --- DISCORD HELPERS ---
async def _event_channel(bot: discord.Bot, event: dict[str, Any]):
    channel = bot.get_channel(event["channel_id"])
    if channel is None:
        channel = await bot.fetch_channel(event["channel_id"])
    return channel


async def _refresh_message(bot: discord.Bot, event_id: str) -> str | None:
    """Redraw a signup message. Returns text for the user if that failed."""
    event = _events.get(event_id)
    if event is None:
        return "This signup is closed."
    try:
        channel = await _event_channel(bot, event)
        await channel.get_partial_message(int(event_id)).edit(
            embed=build_signup_embed(event), view=WowSignupView()
        )
        return None
    except discord.NotFound:
        _events.pop(event_id, None)
        _save_events()
        return "That signup message no longer exists."
    except Exception as exc:
        logger.warning("WoW signup: redraw of %s failed: %s", event_id, exc)
        return f"Saved, but I couldn't redraw the signup: {exc}"


async def _finish(interaction: Interaction, event_id: str, done: str) -> None:
    """After a deferred click on the signup message: redraw it and report."""
    error = await _refresh_message(interaction.client, event_id)
    if error:
        await interaction.followup.send(f"⚠️ {error}", ephemeral=True)
    else:
        await ephemeral_flash(interaction, done)


async def _close_ephemeral(interaction: Interaction, text: str, *, flash: bool) -> None:
    """Replace the ephemeral message a button sat on. Successes vanish; errors stay."""
    try:
        await interaction.edit_original_response(content=text, embed=None, view=None)
        if flash:
            await asyncio.sleep(FLASH_SECONDS)
            await interaction.delete_original_response()
    except discord.HTTPException as exc:
        logger.warning("WoW signup: could not update an ephemeral reply: %s", exc)


async def _event_for(interaction: Interaction, *, leader: bool = False):
    """(event id, event) for the signup message that was clicked, or None after replying."""
    if leader and not has_sensational_shadow(interaction.user, interaction.guild_id):
        rid = role_id(interaction.guild_id, "sensational_shadow")
        who = f"<@&{rid}>" if rid else "the raid leader"
        await interaction.response.send_message(f"🚫 Only {who} can do that.", ephemeral=True)
        return None
    event_id = str(interaction.message.id)
    event = _events.get(event_id)
    if event is None:
        await interaction.response.send_message(CLOSED_TEXT, ephemeral=True)
        return None
    return event_id, event


# =============================================================================
# UI COMPONENTS
# =============================================================================

class SpecButton(Button):
    def __init__(self, event_id: str, cls: str, spec: str):
        super().__init__(label=spec, style=ButtonStyle.primary)
        self.event_id = event_id
        self.cls = cls
        self.spec = spec

    async def callback(self, interaction: Interaction):
        event = _events.get(self.event_id)
        if event is None:
            return await interaction.response.edit_message(content=CLOSED_TEXT, view=None)
        await interaction.response.defer()
        sign_up(event, str(interaction.user.id), self.cls, self.spec)
        _save_events()
        error = await _refresh_message(interaction.client, self.event_id)
        if error:
            await _close_ephemeral(interaction, f"⚠️ {error}", flash=False)
        else:
            await _close_ephemeral(
                interaction, f"✅ Signed up as **{self.spec} {self.cls}**.", flash=True
            )


class SpecPicker(View):
    def __init__(self, event_id: str, cls: str):
        super().__init__(timeout=PICKER_TTL_SEC)
        for spec, _role in CLASSES[cls][1]:
            self.add_item(SpecButton(event_id, cls, spec))


class ClassSelect(Select):
    """Step one of signing up. The specs do not fit in one dropdown (28 > 25)."""

    def __init__(self):
        super().__init__(
            custom_id="wow_signup_class",
            placeholder="Sign up: pick your class…",
            options=[
                SelectOption(label=cls, value=cls, emoji=emoji)
                for cls, (emoji, _specs) in CLASSES.items()
            ],
            row=0,
        )

    async def callback(self, interaction: Interaction):
        found = await _event_for(interaction)
        if found is None:
            return
        cls = self.values[0]
        await interaction.response.send_message(
            f"**{cls}** — pick your spec:",
            view=SpecPicker(found[0], cls),
            ephemeral=True,
        )


class ConfirmView(View):
    def __init__(self, label: str, action: Callable[[Interaction], Awaitable[None]]):
        super().__init__(timeout=PICKER_TTL_SEC)
        button = Button(label=label, style=ButtonStyle.danger)
        button.callback = action
        self.add_item(button)


async def _clear_confirmed(interaction: Interaction, *, event_id: str) -> None:
    event = _events.get(event_id)
    if event is None:
        return await interaction.response.edit_message(content=CLOSED_TEXT, view=None)
    await interaction.response.defer()
    event["signups"].clear()
    event["absent"].clear()
    _save_events()
    error = await _refresh_message(interaction.client, event_id)
    if error:
        await _close_ephemeral(interaction, f"⚠️ {error}", flash=False)
    else:
        await _close_ephemeral(interaction, "✅ Signups cleared.", flash=True)


async def _close_confirmed(interaction: Interaction, *, event_id: str) -> None:
    event = _events.pop(event_id, None)
    if event is None:
        return await interaction.response.edit_message(content=CLOSED_TEXT, view=None)
    await interaction.response.defer()
    _save_events()
    try:
        channel = await _event_channel(interaction.client, event)
        await channel.get_partial_message(int(event_id)).edit(
            embed=build_signup_embed(event, closed=True), view=None
        )
    except Exception as exc:
        logger.warning("WoW signup: closing %s could not update the message: %s", event_id, exc)
        return await _close_ephemeral(
            interaction, f"⚠️ Closed, but I couldn't update the message: {exc}", flash=False
        )
    await _close_ephemeral(interaction, "✅ Signups closed.", flash=True)


class RosterSelect(Select):
    def __init__(self, title: str, pool: list[tuple[str, str]], picked: set[str], guild: discord.Guild, row: int):
        self.pool_ids = {uid for uid, _label in pool}
        if not pool:
            super().__init__(
                placeholder=f"{title} — no signups",
                options=[SelectOption(label="No signups", value="none")],
                disabled=True,
                row=row,
            )
            return
        options = []
        for uid, label in pool:
            member = guild.get_member(int(uid))
            options.append(SelectOption(
                label=(member.display_name if member else f"User {uid}")[:100],
                value=uid,
                description=label,
                default=uid in picked,
            ))
        super().__init__(
            placeholder=f"Pick {title}…",
            options=options,
            min_values=0,
            max_values=len(options),
            row=row,
        )

    async def callback(self, interaction: Interaction):
        values = set(self.values)
        for option in self.options:
            option.default = option.value in values
        self.view.chosen = (self.view.chosen - self.pool_ids) | values
        await interaction.response.edit_message(embed=self.view.draft_embed(), view=self.view)


class RosterView(View):
    """Leader-only draft: one dropdown per role, then publish."""

    def __init__(self, event: dict[str, Any], guild: discord.Guild):
        super().__init__(timeout=ROSTER_TTL_SEC)
        self.event = event
        self.name, _kind, self.size = EVENTS[event["event"]]
        pools = build_pools(event)
        self.chosen = preselect(event, pools, self.size)
        self.unlisted = len(event["signups"]) - sum(len(pool) for pool in pools.values())
        for row, (key, _emoji, title) in enumerate(ROLES):
            self.add_item(RosterSelect(title, pools[key], self.chosen, guild, row))
        publish = Button(label="Publish roster", style=ButtonStyle.success, row=4)
        publish.callback = self._publish
        self.add_item(publish)

    def intro(self) -> str:
        text = f"Adjust the picks, then publish. **{self.name}** takes {self.size}."
        if self.unlisted > 0:
            text += (
                f"\n⚠️ {self.unlisted} signup(s) are not listed: a dropdown holds "
                f"the first {SELECT_MAX} per role."
            )
        return text

    def draft_embed(self) -> discord.Embed:
        return build_roster_embed(self.event, self.chosen, final=False)

    async def _publish(self, interaction: Interaction):
        groups = role_entries(self.event, only=self.chosen)
        picked = [uid for group in groups.values() for uid, _label in group]
        if not picked:
            return await interaction.response.send_message("❌ Nobody is selected.", ephemeral=True)
        if len(picked) > self.size:
            return await interaction.response.send_message(
                f"❌ {len(picked)} selected, but {self.name} takes {self.size}. "
                f"Drop {len(picked) - self.size}.",
                ephemeral=True,
            )
        await interaction.response.defer()
        try:
            channel = await _event_channel(interaction.client, self.event)
            await channel.send(
                content=f"**{self.name} roster:** " + " ".join(f"<@{uid}>" for uid in picked),
                embed=build_roster_embed(self.event, self.chosen, final=True),
                allowed_mentions=discord.AllowedMentions(everyone=False, roles=False, users=True),
            )
        except Exception as exc:
            logger.warning("WoW signup: roster publish failed: %s", exc)
            return await _close_ephemeral(interaction, f"❌ Couldn't publish: {exc}", flash=False)
        await _close_ephemeral(interaction, "✅ Roster published.", flash=True)


class WowSignupView(View):
    """The buttons on a signup message. Persistent: one instance serves every signup."""

    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(ClassSelect())

    @discord.ui.button(label="Not attending", style=ButtonStyle.danger, custom_id="wow_signup_absent", row=1)
    async def absent(self, _button: Button, interaction: Interaction):
        found = await _event_for(interaction)
        if found is None:
            return
        event_id, event = found
        await interaction.response.defer()
        mark_absent(event, str(interaction.user.id))
        _save_events()
        await _finish(interaction, event_id, "✅ Marked as not attending.")

    @discord.ui.button(label="Remove me", style=ButtonStyle.secondary, custom_id="wow_signup_leave", row=1)
    async def leave(self, _button: Button, interaction: Interaction):
        found = await _event_for(interaction)
        if found is None:
            return
        event_id, event = found
        if not remove_member(event, str(interaction.user.id)):
            return await interaction.response.send_message("⚠️ You aren't on this signup.", ephemeral=True)
        await interaction.response.defer()
        _save_events()
        await _finish(interaction, event_id, "✅ Removed.")

    @discord.ui.button(label="Leader: Build roster", style=ButtonStyle.primary, custom_id="wow_signup_roster", row=2)
    async def roster(self, _button: Button, interaction: Interaction):
        found = await _event_for(interaction, leader=True)
        if found is None:
            return
        _event_id, event = found
        if not event["signups"]:
            return await interaction.response.send_message("⚠️ Nobody has signed up yet.", ephemeral=True)
        view = RosterView(event, interaction.guild)
        await interaction.response.send_message(
            view.intro(), embed=view.draft_embed(), view=view, ephemeral=True
        )

    @discord.ui.button(label="Leader: Clear", style=ButtonStyle.secondary, custom_id="wow_signup_clear", row=2)
    async def clear(self, _button: Button, interaction: Interaction):
        found = await _event_for(interaction, leader=True)
        if found is None:
            return
        event_id, event = found
        count = len(event["signups"]) + len(event["absent"])
        await interaction.response.send_message(
            f"Clear all {count} response(s) from this signup?",
            view=ConfirmView("Yes, clear it", partial(_clear_confirmed, event_id=event_id)),
            ephemeral=True,
        )

    @discord.ui.button(label="Leader: Close signups", style=ButtonStyle.secondary, custom_id="wow_signup_close", row=2)
    async def close(self, _button: Button, interaction: Interaction):
        found = await _event_for(interaction, leader=True)
        if found is None:
            return
        await interaction.response.send_message(
            "Close this signup? The buttons are removed and it can't be reopened.",
            view=ConfirmView("Yes, close it", partial(_close_confirmed, event_id=found[0])),
            ephemeral=True,
        )


# =============================================================================
# COG
# =============================================================================

class WowSignupCog(commands.Cog):
    def __init__(self, bot: discord.Bot):
        self.bot = bot
        self._view_registered = False
        _events.clear()
        _events.update(_load_events())

    @commands.Cog.listener()
    async def on_ready(self):
        if self._view_registered:
            return
        self._view_registered = True
        self.bot.add_view(WowSignupView())
        logger.info("WoW signup: %d open signup(s) restored.", len(_events))

    @discord.slash_command(
        name="wow_signup",
        description="Post a WoW: Forever raid or battleground signup in this channel",
        guild_ids=REGISTERED_GUILD_IDS,
    )
    async def wow_signup(
        self,
        ctx: discord.ApplicationContext,
        event: Option(str, "Which raid or battleground", choices=EVENT_CHOICES),
        time: Option(str, "Start time — paste a HammerTime timestamp", max_length=100),
        note: Option(str, "Extra info shown on the signup", required=False, default=None, max_length=300),
    ):
        if not ctx.guild or not is_registered_guild(ctx.guild.id):
            return await safe_reply(ctx, "⛔ Unregistered guild.", ephemeral=True)
        if not has_sensational_shadow(ctx.author, ctx.guild.id):
            rid = role_id(ctx.guild.id, "sensational_shadow")
            who = f"<@&{rid}>" if rid else "the raid leader"
            return await safe_reply(ctx, f"🚫 Only {who} can post a signup.", ephemeral=True)

        await ctx.defer(ephemeral=True)
        name, kind, _size = EVENTS[event]
        data = {
            "guild_id": ctx.guild.id,
            "channel_id": ctx.channel.id,
            "event": event,
            "time": time,
            "note": note,
            "signups": {},
            "absent": [],
        }
        content = f"New {kind.lower()} signup: **{name}**"
        mentions = discord.AllowedMentions.none()
        wow_rid = role_id(ctx.guild.id, "wow")
        if wow_rid:
            content = f"<@&{wow_rid}> {content}"
            mentions = discord.AllowedMentions(
                everyone=False, users=False, roles=[discord.Object(id=wow_rid)]
            )
        try:
            message = await ctx.channel.send(
                content=content,
                embed=build_signup_embed(data),
                view=WowSignupView(),
                allowed_mentions=mentions,
            )
        except Exception as exc:
            logger.error("/wow_signup could not post in %s: %s", ctx.channel.id, exc)
            return await ctx.followup.send(f"❌ Couldn't post the signup here: {exc}", ephemeral=True)

        _events[str(message.id)] = data
        _save_events()
        await ephemeral_flash_followup(ctx, "✅ Signup posted.")


def setup(bot: discord.Bot):
    bot.add_cog(WowSignupCog(bot))
