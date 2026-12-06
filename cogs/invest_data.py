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
STRATEGIES_WEEK = "2026-W50"
STRATEGIES_COUNT = 7

STRATEGIES = [{'title': 'Trust Distribution Serviceability Split',
  'hook': 'A discretionary trust can reduce taxable income for the family and still starve the '
          'borrower of lender-recognised servicing income.',
  'mechanic': 'Trust distributions are assessed by credit through consistency, control, '
              'beneficiary history, financials, and tax returns. Streaming income away from the '
              'applicant may lower the household tax bill, but the lender may only use what lands '
              "in the borrower's return or can be evidenced as recurring trust income under "
              'policy. The structure needs resolutions, financial statements, beneficiary loan '
              'accounts, and cash movement aligned before the application year closes.',
  'retail_trap': 'Retail packaging treats trust income as whatever the accountant says after 30 '
                 'June. Credit then sees irregular distributions, unpaid present entitlements, '
                 'beneficiary loans, and no cash trail to the borrower. The tax structure works '
                 'for the ATO file while the loan fails because serviceability cannot use income '
                 'parked with another beneficiary.',
  'execution': ['**Distribution-to-servicing map** — decide which beneficiary needs assessable '
                'income before year-end resolutions are signed.',
                '**Cash-trail control** — match trust minutes, tax returns, bank transfers, and '
                'beneficiary loan accounts before credit reviews the file.'],
  'drop': 'Trust income only helps borrowing power when the lender can see, test, and use it.'},
 {'title': 'SMSF Lease Related-Party Tripwire',
  'hook': 'An SMSF LRBA can be structurally clean on the loan and still fail because the lease '
          'contaminates the sole-purpose test.',
  'mechanic': 'SMSF property lending is not just LVR, contributions, and rent. The asset type, '
              'tenant, lease terms, market rent evidence, bare trustee documents, liquidity, and '
              'related-party rules decide whether the fund can hold the property without '
              'compliance damage. Business real property can be leased to a related party on '
              'market terms; residential property generally cannot be used by members or '
              'relatives. Credit and compliance both need the lease architecture right before '
              'settlement.',
  'retail_trap': 'Retail execution chases the LRBA approval and leaves lease compliance to the '
                 'accountant after exchange. The lender asks for the lease, valuation, SMSF deed, '
                 'bare trust, and liquidity position; the accountant then finds related-party use, '
                 'non-market rent, or a residential asset problem that should have killed the '
                 'structure before the contract was signed.',
  'execution': ['**Lease legality filter** — classify residential versus business real property '
                'and related-party exposure before loan submission.',
                '**Market-rent evidence pack** — hold comparable rent, executed lease terms, bare '
                'trustee documents, and liquidity modelling in one credit file.'],
  'drop': 'An LRBA is useless if the tenant arrangement breaches the fund before the first '
          'repayment.'},
 {'title': 'Debt Recycling Redraw Contamination',
  'hook': 'Debt recycling fails when deductible and private purposes are mixed inside the same '
          'redraw and offset trail.',
  'mechanic': 'Deductibility follows use of borrowed funds, not the label on the loan. A clean '
              'recycling structure splits non-deductible PPOR debt from investment debt, repays '
              'the private split with cash, redraws for income-producing assets, and keeps the '
              'cash path auditable. Offsets preserve loan purpose; redraw changes the debt. Once '
              'groceries, holidays, shares, and property costs run through the same split, '
              'apportionment replaces clean deductibility.',
  'retail_trap': 'Retail advice says pay down the home loan and redraw to invest without splitting '
                 'limits. The client then redraws for mixed uses, parks borrowed funds in the '
                 'wrong offset, pays private expenses from the investment split, and hands the '
                 'accountant a forensic reconstruction instead of a deductible interest schedule.',
  'execution': ['**Split-before-redraw discipline** — create separate loan limits for each '
                'investment purpose before any recycling transaction.',
                '**Deductibility audit trail** — move borrowed funds directly from redraw to '
                'brokerage, deposit, or deductible cost with no private detours.'],
  'drop': 'The ATO follows the money path, not the strategy name.'},
 {'title': 'Div 7A Repayment Cashflow Choke',
  'hook': 'A Div 7A loan can solve one year of cash extraction and destroy the next year of '
          'servicing through mandatory repayments.',
  'mechanic': 'When company cash is used by shareholders or associates, a complying Div 7A loan '
              'can prevent a deemed unfranked dividend, but the minimum yearly repayment becomes '
              'real cashflow drag. Interest, principal, benchmark rate resets, distributable '
              'surplus, and trust UPE treatment all affect both tax and credit. The borrower may '
              'show income, but credit also sees related-party liabilities and recurring '
              'repayments that reduce NDI.',
  'retail_trap': 'Retail structuring treats Div 7A as an accountant fix after cash has already '
                 'moved. The loan agreement arrives late, MYRs are funded by fresh drawings, UPEs '
                 'sit unresolved, and the credit assessor loads a liability the broker never '
                 'modelled. Tax deferral becomes servicing compression.',
  'execution': ['**MYR stress test** — model principal and benchmark interest repayments before '
                'extracting company cash.',
                '**UPE quarantine ledger** — separate paid entitlements, complying loans, and '
                'private drawings so credit does not treat the whole mess as unstable debt.'],
  'drop': 'Div 7A does not erase cashflow; it schedules it.'},
 {'title': 'Section 100A Family Distribution Audit',
  'hook': 'Family trust distributions are fragile when the tax beneficiary is not the person who '
          'controls or enjoys the cash.',
  'mechanic': 'Section 100A risk appears when trust income is distributed to a lower-tax '
              'beneficiary under a reimbursement agreement and the economic benefit flows '
              'elsewhere. Adult children, parents, bucket companies, unpaid entitlements, circular '
              'payments, and private family expenses all need a commercial story. The tax saving '
              'must survive evidence of who received, controlled, lent back, or consumed the '
              'funds.',
  'retail_trap': 'Retail tax planning spreads income across family members and assumes minutes are '
                 'enough. The ATO then asks where the cash went, who paid whose expenses, why '
                 'entitlements stayed unpaid, and whether the beneficiary had real control. A neat '
                 'resolution does not save a reimbursement arrangement built for rate arbitrage '
                 'only.',
  'execution': ['**Benefit-flow tracing** — document bank movement, beneficiary control, loans, '
                'repayments, and expenses for each distribution.',
                '**Commercial-purpose file** — keep non-tax reasons for the arrangement beside '
                'resolutions, accounts, and beneficiary correspondence.'],
  'drop': 'A trust distribution is only clean when the cash benefit matches the paper '
          'entitlement.'},
 {'title': 'HECS Bonus Income Servicing Drag',
  'hook': 'A strong PAYG borrower can lose capacity when HECS and bonus haircut policy collide in '
          'the same servicing calculator.',
  'mechanic': 'Lenders assess variable income differently: some use 80% of two-year bonus average, '
              'some need YTD evidence, some ignore a one-off spike, and HECS is loaded through '
              'repayment thresholds against taxable income. Salary packaging, overtime, '
              'commissions, RSUs, and bonus timing can lift tax income while also increasing HECS '
              'deductions. The right lender fit is the one that recognises income without '
              'overstating the compulsory repayment drag.',
  'retail_trap': 'Retail submission uses gross package income and assumes the bonus fixes NDI. '
                 'Credit then haircuts the bonus, annualises only base salary, loads HECS at the '
                 'higher repayment tier, and applies living-expense floors. The borrower earns '
                 'more on paper but services less under that lender policy.',
  'execution': ['**Policy matrixing** — compare bonus, commission, overtime, RSU, and HECS '
                'treatment across lenders before ordering valuations.',
                '**Timing evidence control** — align payslips, group certificates, employment '
                'letter, and YTD bonus proof so variable income is usable.'],
  'drop': 'Income that triggers HECS but gets haircut by credit is borrowing-power leakage.'},
 {'title': 'LMI Capitalisation LVR Arbitrage',
  'hook': 'LMI is not just a cost; capitalising it can preserve cash while quietly shifting the '
          'true leverage equation.',
  'mechanic': 'Some lenders allow LMI to be capitalised above the base LVR cap, while others '
              'include it inside the maximum exposure. The difference changes deposit required, '
              'cash buffer, refinance path, and future equity release. Paying LMI upfront protects '
              'loan size but burns liquidity; capitalising preserves cash but increases debt, '
              'interest, and potential DTI pressure. The structure needs a post-settlement LVR and '
              'exit model, not a premium quote in isolation.',
  'retail_trap': 'Retail broking treats the cheapest premium as the answer. The file then lands '
                 'with a lender that caps total exposure, demands extra cash, or leaves the '
                 'borrower above refinanceable LVR after settlement costs. The client saved a few '
                 'dollars on premium and lost the liquidity needed for buffers, repairs, or the '
                 'next acquisition.',
  'execution': ['**Total-exposure comparison** — model base loan, capitalised LMI, duty, fees, and '
                'lender maximum LVR on the same page.',
                '**Refinance-exit maths** — calculate valuation uplift, amortisation, and cash '
                'reduction needed to remove LMI drag later.'],
  'drop': 'LMI arbitrage only works when liquidity, LVR, and exit capacity are priced together.'}]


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
