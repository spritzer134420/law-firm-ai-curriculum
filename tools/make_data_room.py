#!/usr/bin/env python3
"""Generate the synthetic Project Falcon data room (customer contracts, leases) and its answer key.

Deterministic: rerunning produces identical files. All names and terms are fictional.
"""
import csv, pathlib, random, re, html

ROOT = pathlib.Path(__file__).resolve().parent.parent / "lab-files" / "harrow-pike"
DR = ROOT / "corporate" / "matters" / "2026-0417-project-falcon" / "data-room"
KEYS = ROOT / "answer-keys"
rnd = random.Random(417)

CUSTOMERS = [
    ("Northfield Grocers, Inc.", 18.4), ("Bramble & Finch Home Goods LLC", 3.1), ("Keystone Auto Parts Co.", 11.7),
    ("Larkspur Beverage Company", 6.2), ("Orchard Valley Foods, Inc.", 2.4), ("Pinecrest Building Supply LLC", 4.8),
    ("Redwater Chemical Distributors", 9.6), ("Silverline Electronics Retail", 7.3), ("Tallgrass Farm Cooperative", 1.2),
    ("Union Mill Paper Products", 5.5), ("Vantage Pharmacy Holdings", 14.9), ("Westbrook Furniture Group", 2.9),
    ("Alder Creek Outdoor Supply", 1.8), ("Beacon Hill Medical Supply", 8.8), ("Cedar Point Hardware Stores", 3.6),
    ("Driftwood Pet Supply Co.", 2.2), ("Evergreen Office Products", 4.1), ("Foxglove Cosmetics, Inc.", 1.5),
    ("Granite State Tire & Service", 6.9), ("Harborview Seafood Distributors", 3.3), ("Ironwood Tools Corporation", 5.0),
    ("Juniper Lane Apparel", 2.6), ("Kestrel Sporting Goods", 1.9), ("Lakeshore Dairy Cooperative", 12.2),
]

# Planted issue profile per contract number (1-based). Keys: coc, tfc, excl, mfn, law, expiry_months, cap
PLANTED = {
    1: dict(coc="consent", tfc=None, excl=True, mfn=False),
    3: dict(coc="termination", tfc=90, excl=False, mfn=True),
    4: dict(coc="none_assign_only", tfc=None, excl=False, mfn=False),
    7: dict(coc="consent", tfc=None, excl=False, mfn=False),
    9: dict(coc="notice", tfc=None, excl=False, mfn=False),
    11: dict(coc="termination", tfc=None, excl=False, mfn=True),
    14: dict(coc="consent", tfc=60, excl=False, mfn=False),
    15: dict(coc="consent", tfc=None, excl=False, mfn=False),
    17: dict(coc="notice", tfc=None, excl=False, mfn=False),
    19: dict(coc="termination", tfc=None, excl=True, mfn=False),
    22: dict(coc="consent", tfc=None, excl=False, mfn=False),
    24: dict(coc="termination", tfc=90, excl=False, mfn=False),
}
LAWS = ["Ohio", "Delaware", "Illinois", "New York", "Texas", "Ohio", "Ohio", "Pennsylvania"]

ASSIGN = {
    "consent": ("Neither party may assign this Agreement without the prior written consent of the other party. For purposes of this Section, any merger, consolidation, sale of all or substantially all assets, or transfer of more than fifty percent (50%) of the voting equity of Carrier (a \"Change of Control\") shall be deemed an assignment requiring Customer's prior written consent.", "Consent required on change of control", "High"),
    "termination": ("Neither party may assign this Agreement without the prior written consent of the other party, which shall not be unreasonably withheld. Customer may terminate this Agreement upon thirty (30) days' written notice given within ninety (90) days after any Change of Control of Carrier. \"Change of Control\" means the acquisition by any person of more than fifty percent (50%) of the voting equity of Carrier.", "Customer may terminate after change of control", "High"),
    "notice": ("Neither party may assign this Agreement without the prior written consent of the other party, which shall not be unreasonably withheld. Carrier shall notify Customer in writing within thirty (30) days after any change in the ownership of a majority of Carrier's voting equity.", "Notice within 30 days after change of control", "Low"),
    "none_assign_only": ("Neither party may assign or transfer this Agreement, by operation of law or otherwise, without the prior written consent of the other party.", "Anti-assignment only; does not address change of control (check whether 'by operation of law' reaches a stock sale under governing law)", "Medium"),
    "free": ("Either party may assign this Agreement to an affiliate or to a successor by merger or acquisition of all or substantially all of its business without consent, upon written notice to the other party. Any other assignment requires the other party's prior written consent.", "None", "None"),
}


def money(m):
    return f"${m:,.1f} million"


def contract(n, name, rev, prof):
    eff_year = rnd.choice([2022, 2023, 2024, 2025])
    eff_month = rnd.randint(1, 12)
    term = rnd.choice([2, 3, 3, 5])
    exp_year, exp_month = eff_year + term, eff_month
    near = n in (5, 12, 20)  # expiring soon after planned closing (Q1 2027)
    if near:
        exp_year, exp_month = 2027, rnd.choice([2, 3, 4])
    law = LAWS[n % len(LAWS)]
    coc = prof.get("coc", "free")
    tfc = prof.get("tfc")
    excl = prof.get("excl", False)
    mfn = prof.get("mfn", False)
    cap_mult = rnd.choice([1, 2, 12])
    auto = n % 4 != 0
    a_text, a_key, a_risk = ASSIGN[coc]
    month = ["January","February","March","April","May","June","July","August","September","October","November","December"]
    sec = []
    sec.append(f"MASTER TRANSPORTATION SERVICES AGREEMENT\nContract No. CA-{n:02d}\n\nThis Master Transportation Services Agreement (this \"Agreement\") is entered into as of {month[eff_month-1]} 1, {eff_year} (the \"Effective Date\") between Calloway Freight Systems, Inc., a Delaware corporation (\"Carrier\"), and {name} (\"Customer\").")
    sec.append(f"1. SERVICES. Carrier shall provide truckload, less-than-truckload and freight brokerage services as requested by Customer under shipment orders issued under this Agreement. Estimated annual shipping volume: {money(rev)}. Rates are set out in Schedule A.")
    renew = " This Agreement shall automatically renew for successive one (1) year periods unless either party gives written notice of non-renewal at least ninety (90) days before the end of the then-current term." if auto else " This Agreement shall not renew automatically."
    sec.append(f"2. TERM. The initial term begins on the Effective Date and ends on {month[exp_month-1]} 1, {exp_year}.{renew}")
    t = "3. TERMINATION. Either party may terminate this Agreement upon written notice if the other party materially breaches this Agreement and fails to cure within thirty (30) days after notice."
    if tfc:
        t += f" In addition, Customer may terminate this Agreement for convenience at any time upon {tfc} days' written notice to Carrier."
    sec.append(t)
    if excl:
        sec.append("4. EXCLUSIVITY. During the term and for twelve (12) months thereafter, Carrier shall not provide dedicated fleet services to any Competitor of Customer within the States of Ohio, Indiana and Michigan. \"Competitor\" means any retailer or distributor whose principal business competes with Customer's.")
    else:
        sec.append("4. NON-EXCLUSIVITY. This Agreement is non-exclusive. Nothing in this Agreement restricts Carrier from providing services to any other person.")
    if mfn:
        sec.append("5. PRICING. Rates are fixed for the first contract year and thereafter adjust annually by the change in the Producer Price Index for truck transportation. Carrier represents that the rates offered to Customer are no less favorable than the rates Carrier offers to any other customer for substantially similar volumes and lanes, and Carrier shall promptly extend any more favorable rate to Customer.")
    else:
        sec.append("5. PRICING. Rates are fixed for the first contract year and thereafter adjust annually by the change in the Producer Price Index for truck transportation, unless the parties agree otherwise in writing.")
    cap_text = {1: "the total fees paid by Customer in the twelve (12) months preceding the claim", 2: "two times (2x) the total fees paid by Customer in the twelve (12) months preceding the claim", 12: "$100,000 per shipment"}[cap_mult]
    sec.append(f"6. LIABILITY. Carrier's liability for loss of or damage to cargo is governed by 49 U.S.C. § 14706, subject to a limit of $100,000 per shipment unless a higher value is declared in writing. Except for indemnification obligations and gross negligence or willful misconduct, each party's aggregate liability under this Agreement shall not exceed {cap_text}.")
    sec.append("7. INSURANCE. Carrier shall maintain auto liability insurance of at least $2,000,000 per occurrence and cargo insurance of at least $250,000 per shipment.")
    sec.append(f"8. ASSIGNMENT. {a_text}")
    sec.append(f"9. GOVERNING LAW. This Agreement is governed by the laws of the State of {law}, without regard to its conflict of laws principles.")
    sec.append("10. ENTIRE AGREEMENT. This Agreement, together with its Schedules and shipment orders, is the entire agreement of the parties regarding its subject matter.")
    sec.append(f"CALLOWAY FREIGHT SYSTEMS, INC.\nBy: ______________________\n\n{name.upper()}\nBy: ______________________")
    text = "\n\n".join(sec) + "\n"
    issues = []
    if coc in ("consent", "termination"):
        issues.append(a_key)
    elif coc in ("notice", "none_assign_only"):
        issues.append(a_key)
    if tfc:
        issues.append(f"Termination for convenience on {tfc} days")
    if excl:
        issues.append("Exclusivity restricts Carrier (and, after closing, possibly Buyer's affiliates) in OH, IN, MI")
    if mfn:
        issues.append("Most-favored-customer pricing")
    if near:
        issues.append(f"Expires {month[exp_month-1]} {exp_year}, shortly after expected closing")
    risk_order = {"High": 3, "Medium": 2, "Low": 1, "None": 0}
    risk = a_risk
    if tfc and risk_order[risk] < 2:
        risk = "Medium"
    if excl and risk_order[risk] < 2:
        risk = "Medium"
    if mfn and risk_order[risk] < 2:
        risk = "Medium"
    if near and risk_order[risk] < 1:
        risk = "Low"
    row = dict(file=f"CA-{n:02d}.md", customer=name, annual_volume_musd=rev, change_of_control=a_key if coc != "free" else "None",
               termination_for_convenience=f"{tfc} days" if tfc else "None", exclusivity="Yes" if excl else "No", mfn="Yes" if mfn else "No",
               governing_law=law, initial_term_end=f"{exp_year}-{exp_month:02d}-01", auto_renew="Yes" if auto else "No",
               risk=risk if risk != "None" else "None", issues="; ".join(issues) or "None")
    return text, row


def leases():
    a = """LEASE AGREEMENT (EXCERPT)
Premises: 1100 Gateway Commerce Drive, Columbus, Ohio (headquarters and cross-dock facility)
Landlord: Gateway Commerce Partners LP
Tenant: Calloway Freight Systems, Inc.
Term: January 1, 2022 through December 31, 2031
Base rent: $1,480,000 per year, escalating 2.5% annually

14. ASSIGNMENT AND SUBLETTING. Tenant shall not assign this Lease or sublet any part of the Premises without Landlord's prior written consent, which shall not be unreasonably withheld. A transfer of fifty percent (50%) or more of the stock of Tenant, whether in one or a series of transactions, shall be deemed an assignment for purposes of this Section 14.

22. GOVERNING LAW. This Lease is governed by the laws of the State of Ohio.
"""
    b = """LEASE AGREEMENT (EXCERPT)
Premises: 4500 Riverport Road, Memphis, Tennessee (truck terminal)
Landlord: Riverport Logistics Park LLC
Tenant: Calloway Freight Systems, Inc.
Term: July 1, 2024 through June 30, 2029
Base rent: $612,000 per year

12. ASSIGNMENT. Tenant may not assign this Lease without Landlord's consent. Landlord's consent is not required for an assignment to an affiliate of Tenant or for a change in ownership of Tenant, provided Tenant gives Landlord written notice within fifteen (15) days thereafter.

19. GOVERNING LAW. This Lease is governed by the laws of the State of Tennessee.
"""
    return a, b


def main():
    cc = DR / "customer-contracts"
    cc.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, (name, rev) in enumerate(CUSTOMERS, start=1):
        prof = PLANTED.get(i, {})
        text, row = contract(i, name, rev, prof)
        (cc / f"CA-{i:02d}.md").write_text(text)
        rows.append(row)
    ld = DR / "leases"
    ld.mkdir(parents=True, exist_ok=True)
    a, b = leases()
    (ld / "lease-columbus-hq.md").write_text(a)
    (ld / "lease-memphis-terminal.md").write_text(b)
    KEYS.mkdir(parents=True, exist_ok=True)
    with open(KEYS / "falcon-customer-contracts-key.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    extra = [dict(file="leases/lease-columbus-hq.md", issue="50% stock transfer deemed assignment; landlord consent required (not unreasonably withheld)", risk="High"),
             dict(file="leases/lease-memphis-terminal.md", issue="Change in ownership allowed; notice within 15 days after", risk="Low")]
    with open(KEYS / "falcon-leases-key.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "issue", "risk"])
        w.writeheader()
        w.writerows(extra)
    hi = [r for r in rows if r["risk"] == "High"]
    print(f"{len(rows)} contracts, {len(hi)} high risk:", ", ".join(r["file"] for r in hi))


if __name__ == "__main__":
    main()
