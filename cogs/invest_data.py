"""Curated AU property picks and mortgage strategy content for invest_bot."""

DISCLAIMER = (
    "Educational discussion only — not personal financial advice. "
    "Talk to a licensed Australian mortgage broker for your situation."
)

DISCLAIMER_SHORT = "Educational discussion only — not personal financial advice."

# type: rental = yield-focused, growth = capital-growth-focused
PROPERTIES = [
    {"id": "parra-2br-unit", "type": "rental", "suburb": "Parramatta", "state": "NSW",
     "price": 620000, "beds": 2, "ptype": "Unit", "rent_wk": 580, "yield": 4.9,
     "hook": "Strong tenant demand near transport and university corridor."},
    {"id": "merrylands-3br-house", "type": "rental", "suburb": "Merrylands", "state": "NSW",
     "price": 980000, "beds": 3, "ptype": "House", "rent_wk": 750, "yield": 4.0,
     "hook": "Family rental stock with consistent enquiry in Greater Western Sydney."},
    {"id": "geelong-2br-unit", "type": "rental", "suburb": "Geelong", "state": "VIC",
     "price": 480000, "beds": 2, "ptype": "Unit", "rent_wk": 480, "yield": 5.2,
     "hook": "Affordable entry with solid yield outside Melbourne CBD."},
    {"id": "logan-4br-house", "type": "rental", "suburb": "Logan Central", "state": "QLD",
     "price": 650000, "beds": 4, "ptype": "House", "rent_wk": 620, "yield": 5.0,
     "hook": "Large-format housing popular with multi-income tenant profiles."},
    {"id": "salisbury-3br-house", "type": "rental", "suburb": "Salisbury", "state": "SA",
     "price": 580000, "beds": 3, "ptype": "House", "rent_wk": 520, "yield": 4.7,
     "hook": "Northern Adelaide pocket with improving rental tightness."},
    {"id": "braddon-1br-unit", "type": "rental", "suburb": "Braddon", "state": "ACT",
     "price": 520000, "beds": 1, "ptype": "Unit", "rent_wk": 550, "yield": 5.5,
     "hook": "Inner-city unit market with high occupancy near civic employment."},
    {"id": "maylands-2br-unit", "type": "growth", "suburb": "Maylands", "state": "WA",
     "price": 550000, "beds": 2, "ptype": "Unit", "growth_5y": 6.8,
     "hook": "Rail-linked infill suburb with lifestyle-led buyer demand."},
    {"id": "mooloolaba-2br-unit", "type": "growth", "suburb": "Mooloolaba", "state": "QLD",
     "price": 890000, "beds": 2, "ptype": "Unit", "growth_5y": 7.2,
     "hook": "Coastal corridor with interstate migration tailwinds."},
    {"id": "footscray-2br-unit", "type": "growth", "suburb": "Footscray", "state": "VIC",
     "price": 580000, "beds": 2, "ptype": "Unit", "growth_5y": 5.9,
     "hook": "Inner-west gentrification and transport upgrades support values."},
    {"id": "newcastle-3br-house", "type": "growth", "suburb": "Newcastle", "state": "NSW",
     "price": 920000, "beds": 3, "ptype": "House", "growth_5y": 6.1,
     "hook": "Regional city re-rate story with infrastructure and employment depth."},
    {"id": "north-hobart-3br-house", "type": "growth", "suburb": "North Hobart", "state": "TAS",
     "price": 780000, "beds": 3, "ptype": "House", "growth_5y": 5.4,
     "hook": "Tight listing supply in character suburbs near CBD."},
    {"id": "belconnen-2br-unit", "type": "growth", "suburb": "Belconnen", "state": "ACT",
     "price": 490000, "beds": 2, "ptype": "Unit", "growth_5y": 5.0,
     "hook": "Government-adjacent employment base supports resale liquidity."},
]

# Mb daily strategy posts — 7 entries per ISO week (Mon=index 0 … Sun=index 6).
# Replaced weekly by Cursor Automation — see .cursor/rules/mb-daily-strategy-post.mdc
STRATEGIES_WEEK = "2026-W49"
STRATEGIES_COUNT = 7

STRATEGIES = [
    {
        "title": "Bucket Company Franking Capacity Lock",
        "hook": (
            "A bucket company only works when the trust distribution, tax rate, franking account, "
            "and cash extraction path are engineered as one system."
        ),
        "mechanic": (
            "A corporate beneficiary can cap tax at the company rate and hold retained profit for later "
            "deployment, but the franking account becomes part of the architecture. Dividends paid out later "
            "carry franking credits only if the company has paid tax and the distribution chain is clean. "
            "The trust resolution, UPE treatment, Div 7A terms, and cash control must line up or the structure "
            "creates tax deferral on paper while credit sees trapped cash."
        ),
        "retail_trap": (
            "Retail structuring says 'send it to the bucket company' and stops there. The company then pays "
            "tax, leaves the UPE unpaid, lends money back to the controllers, or pays an unfranked dividend "
            "because nobody tracked the franking account or Div 7A minimum yearly repayment impact."
        ),
        "execution": [
            "**Franking ledger control** — reconcile tax paid, franking credits, dividends, and beneficiary "
            "top-up tax before any cash extraction.",
            "**UPE-to-loan mapping** — classify each bucket company entitlement as paid, quarantined, or on "
            "complying Div 7A terms before credit reads the balance sheet.",
        ],
        "drop": (
            "A bucket company without a franking and extraction plan is just retained earnings behind glass."
        ),
    },
    {
        "title": "SMSF LRBA Liquidity Haircut",
        "hook": (
            "The SMSF borrowing limit is not the purchase price; it is the fund's ability to survive "
            "settlement, buffers, and contribution timing without breaching the deed."
        ),
        "mechanic": (
            "An LRBA sits inside a fund with contributions, pensions, insurance, accounting fees, land tax, "
            "repairs, and mandatory liquidity overlays. Lenders haircut rent, cap LVR, test member "
            "contributions, and require post-settlement cash in the SMSF after costs. A property that works "
            "at 70% LVR outside super can fail inside super because the fund cannot run dry after stamp duty."
        ),
        "retail_trap": (
            "The retail broker calculates deposit plus stamp duty and ignores liquidity. Credit then asks for "
            "the fund deed, investment strategy, member balances, contribution history, lease, and bare trustee "
            "documents; the approval shrinks because the SMSF has no spare cash after settlement."
        ),
        "execution": [
            "**Post-settlement cash test** — model duty, legal, bare trust costs, repairs, land tax, and lender "
            "liquidity before setting the auction limit.",
            "**Contribution evidence stack** — align concessional/non-concessional capacity, employer SG flow, "
            "member ages, and pension phase risk before credit submission.",
        ],
        "drop": (
            "An LRBA fails at the cash buffer before it fails at the interest rate."
        ),
    },
    {
        "title": "NPR Add-Back Cashflow Bridge",
        "hook": (
            "A low taxable income borrower can still service when non-recurring expenses are rebuilt correctly "
            "instead of left buried in the P&L."
        ),
        "mechanic": (
            "Self-employed servicing is built from taxable income plus policy-accepted add-backs, not vibes. "
            "NPR items, depreciation, interest, one-off legal costs, abnormal repairs, director wages, and "
            "private-use adjustments can change NDI if the lender accepts the evidence. The tax return reduces "
            "ATO income; the credit memo reconstructs commercial cashflow without inventing income."
        ),
        "retail_trap": (
            "Retail packaging uploads financials and accepts the net profit line. The assessor sees a weak DSCR, "
            "ignored add-backs, unexplained director loans, and BAS turnover that does not reconcile to the P&L; "
            "the deal dies with usable cashflow still sitting in the notes."
        ),
        "execution": [
            "**Add-back evidence pack** — tie every NPR, depreciation, interest, and abnormal expense to ledger "
            "extracts, accountant notes, and lender policy.",
            "**BAS-to-P&L reconciliation** — explain turnover, GST timing, cash receipts, and debtor movement "
            "before credit treats variance as income instability.",
        ],
        "drop": (
            "Taxable profit is the starting point; lender-accepted cashflow is the borrowing weapon."
        ),
    },
    {
        "title": "DTI Guarantor Compression",
        "hook": (
            "A guarantor can reduce LVR pain while still making the application fail through DTI and contingent "
            "liability loading."
        ),
        "mechanic": (
            "Family guarantee structures can split security from serviceability, but APRA-style DTI controls, "
            "NDI floors, living expenses, and guarantor existing debts still matter. Some lenders load the "
            "guarantee exposure, some assess only limited guarantees, and some refuse complex cross-security. "
            "The deal needs the minimum guarantee amount, clean servicing borrower, and guarantor exit trigger."
        ),
        "retail_trap": (
            "Retail advice treats the parent home as a deposit substitute and ignores the guarantor's own credit "
            "file. Credit loads the guarantee, finds the parents near retirement or already leveraged, then "
            "declines the child despite low effective LVR."
        ),
        "execution": [
            "**Limited guarantee sizing** — set the guarantee only to the amount needed to avoid LMI or policy "
            "failure, not the whole debt.",
            "**Exit-event modelling** — pre-calculate equity release, amortisation, valuation uplift, or cash "
            "reduction needed to discharge the guarantor.",
        ],
        "drop": (
            "A guarantee fixes deposit friction, not a broken servicing equation."
        ),
    },
    {
        "title": "Cross-Collateral LVR Hostage",
        "hook": (
            "Cross-collateralisation turns one property problem into a portfolio-wide credit event when equity "
            "release is needed."
        ),
        "mechanic": (
            "When multiple securities sit behind one debt stack, the lender controls release, substitutions, "
            "valuations, LVR, and cash-out purpose across the lot. A weak valuation on one property can trap "
            "equity in another. Standalone splits preserve optionality: each asset carries its own loan, offset, "
            "limit, and refinance path without dragging the whole portfolio through one credit committee."
        ),
        "retail_trap": (
            "Retail structuring cross-secs everything because it makes the first approval easy. Three years later "
            "the investor wants one sale, one equity release, or one refinance, and the bank revalues every "
            "security before allowing movement of a single title."
        ),
        "execution": [
            "**Standalone security map** — isolate each title, debt limit, offset, and guarantee so equity can "
            "move without full portfolio consent.",
            "**Release-condition maths** — model lender LVR after partial discharge, substitution, and valuation "
            "haircut before signing the next purchase contract.",
        ],
        "drop": (
            "Equity is not liquid when one lender holds every title hostage."
        ),
    },
    {
        "title": "Low-Doc GST Turnover Mismatch",
        "hook": (
            "Alt-doc servicing collapses when BAS turnover, accountant declarations, and bank credits tell three "
            "different income stories."
        ),
        "mechanic": (
            "Low-doc and alt-doc loans still need a coherent income trail. Lenders triangulate BAS turnover, GST "
            "registration, business account credits, accountant letters, ABN age, industry margin, and liabilities. "
            "Gross receipts are not net income, and GST-inclusive deposits overstate capacity if the margin and "
            "tax obligations are not stripped back."
        ),
        "retail_trap": (
            "Retail packaging grabs the biggest number from BAS, annualises it, and calls it income. Credit then "
            "finds unpaid GST, lumpy deposits, related-party transfers, and no margin explanation; the lender "
            "cuts income or asks for full financials the borrower was trying to avoid."
        ),
        "execution": [
            "**BAS margin bridge** — convert GST-inclusive turnover into lender-usable net income with industry "
            "margin, tax debt, and creditor movement shown.",
            "**Bank-credit hygiene** — remove transfers, refunds, and related-party deposits before the assessor "
            "does it with a harsher haircut.",
        ],
        "drop": (
            "Alt-doc is evidence-light, not logic-free."
        ),
    },
    {
        "title": "Land Tax Duty Stack Drag",
        "hook": (
            "The acquisition cost is not the deposit; it is stamp duty, land tax exposure, surcharge rules, and "
            "holding-cost drag stacked before the first tenant pays rent."
        ),
        "mechanic": (
            "State taxes change the real LVR and cash-on-cash return. Stamp duty consumes equity upfront; land "
            "tax thresholds, absentee or foreign surcharges, trust surcharge rules, aggregation, and company "
            "ownership can add annual drag. The loan might be approved at 80% LVR while the investor's actual "
            "cash position is smashed by non-deductible entry costs and recurring state tax."
        ),
        "retail_trap": (
            "Retail advice compares purchase price and rent, then forgets duty, trust land tax, state aggregation, "
            "vacancy, repairs, and strata special levies. The investor settles correctly funded on paper and "
            "immediately needs working capital because the state tax layer was never in the cash model."
        ),
        "execution": [
            "**State-tax stack model** — calculate duty, surcharge purchaser duty, land tax aggregation, trust "
            "rules, and annual thresholds before lender selection.",
            "**Working-capital reserve** — separate deposit funds from repairs, vacancy, land tax, strata, and "
            "cashflow buffer so settlement does not empty the structure.",
        ],
        "drop": (
            "The state tax bill is part of the leverage ratio whether the broker models it or not."
        ),
    },
]


def strategy_index_for_weekday(weekday: int | None = None) -> int:
    """Map Australia/Sydney weekday to STRATEGIES index (Mon=0 … Sun=6)."""
    if weekday is None:
        from zoneinfo import ZoneInfo
        from datetime import datetime
        weekday = datetime.now(ZoneInfo("Australia/Sydney")).weekday()
    return weekday % STRATEGIES_COUNT


def strategy_for_today() -> dict:
    if len(STRATEGIES) != STRATEGIES_COUNT:
        raise ValueError(
            f"STRATEGIES must contain exactly {STRATEGIES_COUNT} entries for weekday mapping; "
            f"got {len(STRATEGIES)} (week {STRATEGIES_WEEK})"
        )
    return STRATEGIES[strategy_index_for_weekday()]


def _clip(text: str, limit: int = 1024) -> str:
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"


def strategy_embed_parts(item: dict) -> dict:
    """Build title, description, and field list for Mb daily strategy Discord embed."""
    if "hook" in item:
        title = f"📋 Daily Strategy — {item['title']}"
        description = _clip(f"**The Hook**\n{item['hook']}", 4096)
        fields = [
            ("The Mechanic", _clip(item["mechanic"])),
            ("The Retail Trap", _clip(item["retail_trap"])),
            ("The Execution", _clip("\n".join(f"• {line}" for line in item["execution"]))),
            ("The Drop", _clip(item["drop"])),
        ]
        if item.get("source"):
            ref = item["source"]
            if item.get("link"):
                ref = f"{ref}\n{item['link']}"
            fields.append(("Reference", _clip(ref)))
        return {"title": title, "description": description, "fields": fields}

    # Legacy weekly format fallback
    return {
        "title": f"📋 Daily Strategy — {item['title']}",
        "description": item.get("body", ""),
        "fields": [
            ("Source", item["source"]),
            ("Read more", item.get("link", "—")),
        ] if item.get("source") else [],
    }

# Top Sydney suburbs for curated daily rotation (Week 1–4 engagement loop)
SYDNEY_DAILY_ROTATION = [
    "Parramatta", "Croydon Park", "Merrylands", "Blacktown", "Liverpool",
    "Auburn", "Bankstown", "Penrith", "Ryde", "Hurstville",
]

WEEKLY_DIGEST_LINES = [
    "RBA cash rate — check latest decision at rba.gov.au/statistics/cash-rate/",
    "Domain weekly market wrap — indicative clearance and listing trends nationally.",
    "Investor focus: compare gross yield vs 12m growth in corridors you are researching.",
    "Broker discussion point: stress-test at +3% above your quoted rate before committing.",
]
