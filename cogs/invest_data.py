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
STRATEGIES_WEEK = "2026-W51"
STRATEGIES_COUNT = 7

STRATEGIES = [{'title': 'Trust Appointer Control Gap',
  'hook': 'A trust can protect assets on paper and still leave the borrower with no usable '
          'control in credit.',
  'mechanic': 'Lenders do not just read the distribution line. They test who controls the '
              'trustee, who can replace the trustee, who signs resolutions, where cash lands, '
              'and whether trust income is recurring to the applicant. A borrower who receives '
              'income but has no appointer control, no trustee directorship, and no reliable '
              'beneficiary history may be treated as a passenger. The tax structure can be '
              'sound while credit excludes the cashflow because control and continuity sit '
              'elsewhere.',
  'retail_trap': 'Retail packaging uploads the trust tax return and assumes assessable income '
                 'equals usable income. The assessor then sees a corporate trustee controlled '
                 'by another family member, appointer power sitting with parents, UPEs instead '
                 'of paid distributions, and no bank trail to the applicant. Asset protection '
                 'survives; serviceability does not.',
  'execution': ['**Control register** — map appointor, trustee, directors, shareholders, '
                'beneficiaries, UPEs, and loan accounts before lender selection.',
                '**Income-use evidence** — align resolutions, tax returns, bank transfers, and '
                'borrower living-cost funding for the same financial years.'],
  'drop': 'Borrowing power follows enforceable control, not family intent.'},
 {'title': 'SMSF Related-Party Rate Reset',
  'hook': 'A related-party SMSF loan can look cheap until safe-harbour rates convert the '
          'structure into a repayment choke.',
  'mechanic': "An SMSF LRBA funded by a related party still needs arm's-length terms: written "
              'loan agreement, commercial LVR, principal-and-interest schedule, registered '
              'security where required, and interest aligned to ATO safe-harbour guidance or '
              "defensible market evidence. When rates reset, the fund's contribution inflow, "
              'rental income, liquidity buffer, and pension obligations must carry the higher '
              "repayment without member leakage or non-arm's-length income exposure.",
  'retail_trap': 'Retail execution treats the related-party loan as flexible family funding. '
                 'The accountant then has to repair missing documents, below-market interest, '
                 'rolled-up repayments, or terms a bank would never write. The ATO issue is '
                 "compliance; the credit issue is that the fund's cashflow model was built on "
                 'a fake repayment number.',
  'execution': ['**Safe-harbour repayment model** — stress the LRBA at current ATO benchmark '
                'terms before contract exchange.',
                '**Liquidity buffer file** — hold contribution caps, rent evidence, fund '
                'expenses, pension payments, and loan terms in one audit pack.'],
  'drop': 'A family lender does not make an SMSF loan exempt from commercial maths.'},
 {'title': 'Debt Recycling Offset Sequencing',
  'hook': 'Debt recycling breaks when clean borrowed money pauses in the same offset as wages, '
          'rent, and groceries.',
  'mechanic': 'Deductibility follows the use and trace of borrowed funds. A clean sequence '
              'repays the private PPOR split with cash, redraws from a separate investment '
              'split, and sends those funds directly to the income-producing asset or '
              'deductible cost. Offsets preserve the loan balance; redraw creates a new '
              'borrowing purpose. If recycled funds sit in a mixed offset with salary and '
              'private spending, the audit trail shifts from mechanical to forensic.',
  'retail_trap': 'Retail advice says keep everything in offset because it saves interest. The '
                 'borrower then redraws investment funds, parks them with personal cash, pays '
                 'private bills from the same pool, and asks the accountant to reconstruct '
                 'purpose months later. The interest claim becomes apportioned or disallowed '
                 'because the money trail was contaminated before settlement.',
  'execution': ['**Split-and-send sequence** — create separate limits and move redraw funds '
                'directly to brokerage, deposit trust, or deductible invoices.',
                '**Offset quarantine** — keep private cash offsets away from investment redraw '
                'pathways and document every transfer reference.'],
  'drop': 'The ATO audits money movement, not the intention written in the diary.'},
 {'title': 'Franking Credit Servicing Mirage',
  'hook': 'Franked dividends can lift taxable income while giving the credit assessor less '
          'usable cashflow than the tax return implies.',
  'mechanic': 'Franking credits are tax attributes, not bankable income. A borrower may show '
              'grossed-up dividend income and refundable credits in the return, but lenders '
              'usually focus on recurring cash dividends, company capacity to keep paying, '
              'ownership control, retained earnings, and distribution history. A bucket '
              'company can manage tax leakage, but if profits are retained or dividends are '
              "irregular, the shareholder's servicing income may be shaded or ignored.",
  'retail_trap': 'Retail packaging treats the tax return gross-up as income and forgets the '
                 'cash dividend actually received. Credit then removes the franking credit, '
                 'averages the dividend, asks for company financials, and sees profits trapped '
                 'in the company for working capital or Div 7A management. The tax outcome '
                 'looks efficient while NDI collapses.',
  'execution': ['**Cash-dividend schedule** — separate franked cash paid, franking credits, '
                'refunds, and retained company profits across two years.',
                '**Company-capacity proof** — provide financials, minutes, solvency position, '
                'and dividend policy that supports recurrence.'],
  'drop': 'Franking credits reduce tax; they do not repay the loan.'},
 {'title': 'RSU Vesting HECS Haircut',
  'hook': 'RSUs can push a PAYG borrower into higher HECS drag while the lender still '
          'discounts the equity income.',
  'mechanic': 'Employee share income is assessed through vesting history, sale evidence, '
              'employer policy, foreign exchange, withholding, and lender appetite for '
              'variable remuneration. The same vesting event can increase taxable income and '
              'compulsory HECS repayment while credit uses only a shaded two-year average or '
              'excludes a one-off grant. Base salary may be stable, but NDI is squeezed when '
              'the obligation is loaded at tax income and the income is recognised at credit '
              'income.',
  'retail_trap': 'Retail submission annualises the latest payslip and assumes the RSU vest '
                 'fixes capacity. The assessor then removes unvested awards, haircuts vested '
                 'equity, ignores future grant letters, and loads HECS against the higher '
                 'taxable position. The borrower has more gross income and less policy '
                 'capacity.',
  'execution': ['**Variable-income lender matrix** — compare RSU, bonus, commission, and HECS '
                'treatment before valuation spend.',
                '**Vesting evidence pack** — align equity plan, vesting statements, payslips, '
                'tax return labels, sale receipts, and employer letter.'],
  'drop': 'Income that lifts HECS but fails lender policy is dead weight in servicing.'},
 {'title': 'Security Substitution LVR Snare',
  'hook': 'A portfolio can look liquid until the lender refuses to release one security '
          'without revaluing the whole chain.',
  'mechanic': 'Security substitution and release depend on current LVR, valuation policy, '
              'mortgage insurer consent, guarantor exposure, loan purpose, and whether '
              'facilities are cross-collateralised. Selling or refinancing one asset can force '
              'updated valuations on all linked securities. If one valuation lands short, the '
              'bank can demand debt reduction, cash top-up, or keep the property tied to the '
              'group facility.',
  'retail_trap': 'Retail structuring cross-collateralises because it reduces cash needed on '
                 'day one. Years later, the investor tries to sell, refinance, or release a '
                 'guarantor and discovers the bank controls the exit maths across the full '
                 'pool. One soft valuation traps equity that looked available in the '
                 'spreadsheet.',
  'execution': ['**Release-LVR modelling** — test each property as standalone security after '
                'valuation haircuts, LMI rules, and sale costs.',
                '**Facility isolation plan** — avoid tying clean equity, guarantor support, '
                'and investment debt into one lender-controlled net.'],
  'drop': 'Equity is not usable while the bank holds it hostage across securities.'},
 {'title': 'Entity Duty Surcharge Stack',
  'hook': 'The wrong purchaser entity can turn a good yield into dead cash through duty, '
          'surcharge, and land-tax drag.',
  'mechanic': 'Trusts, companies, individuals, and SMSFs are not taxed the same across states. '
              'Duty concessions, foreign-person rules, absentee-owner surcharges, land-tax '
              'thresholds, trust surcharge provisions, and aggregation can change the holding '
              'cost before the first tenant pays rent. The optimal entity is not the one with '
              'the neatest asset-protection story; it is the one whose tax leakage, '
              'financeability, control, and exit pathway survive the target state rules.',
  'retail_trap': 'Retail advice picks a trust because it sounds sophisticated, then discovers '
                 'no land-tax threshold, surcharge exposure from deed wording, higher duty, '
                 'lender restrictions, or refinance limits. The structure protected an asset '
                 'while quietly taxing the yield out of the deal.',
  'execution': ['**State-by-state leakage table** — model duty, annual land tax, surcharge '
                'risk, lender appetite, and exit CGT before signing.',
                '**Deed and ownership review** — check foreign-person clauses, beneficiary '
                'classes, trustee control, and finance policy before exchange.'],
  'drop': 'Entity choice is a cashflow equation before it is an asset-protection slogan.'}]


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
