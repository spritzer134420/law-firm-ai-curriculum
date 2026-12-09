#!/usr/bin/env python3
"""Write the hand-authored Harrow & Pike firm and corporate lab documents. All content is fictional."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent / "lab-files" / "harrow-pike"
F = "corporate/matters/2026-0417-project-falcon"
D = {}

D["README.md"] = """# Harrow & Pike LLP lab files

Everything in this folder is **fictional and synthetic**, written for the Law Firm AI Infrastructure course. Names, companies, agreements, policies and the states of Franklin, Columbia, Lincoln and Madison are invented. Nothing here is legal advice or a template.

## Layout
- `firm/` firm profile, policy manual, draft AI policy, approved tools list, a client's outside counsel guidelines
- `corporate/playbooks/` the corporate group's buyer-side SPA playbook
- `corporate/matters/2026-0417-project-falcon/` Meridian Logistics Holdings' acquisition of Calloway Freight Systems: matter memo, SPA excerpts, disclosure schedule and a data room of 24 customer contracts, 2 leases and 2 employment agreements
- `employment/` the L&E group's handbook review matter for Brightwater Retail Group, a fictional state requirements reference and the firm's handbook checklist
- `knowledge/` firm-wide knowledge documents used for the Q&A layer
- `evals/` test sets for measuring output quality
- `answer-keys/` keys for the diligence and handbook exercises. Don't open these until you've run the exercise.
- `solutions/` reference skills and configuration files, for when you're stuck

## Rule for every lab
Use these files only. Never put real client or firm material into a personal AI account.
"""

D["firm/firm-profile.md"] = """# Harrow & Pike LLP: firm profile (fictional)

- **Size:** about 650 attorneys (210 partners, 380 associates, 60 counsel and staff attorneys); 1,100 total personnel
- **Offices:** Chicago (headquarters), Columbus, New York, Washington DC, Dallas
- **Practices:** Corporate (M&A, private equity, finance) about 40% of revenue; Labor & Employment about 22%; Litigation 20%; Real Estate 10%; Tax 8%
- **Systems:** Microsoft 365 (Outlook, Teams, SharePoint, OneDrive) on a single Entra ID tenant; iManage Work Cloud (cloudimanage.com) as the document management system, organized by client-matter workspaces; time entry and billing in a separate financial system
- **Matter numbering:** YYYY-NNNN, for example 2026-0417. Workspaces are named "Client Name - Matter Name (YYYY-NNNN)"
- **Security:** matter-centric security in iManage. About 6% of matters are ethically walled. Lateral partners trigger screening memos
- **Governance:** an AI Committee formed in 2026 (Managing Partner, General Counsel, CIO, Director of Knowledge Management, heads of Corporate and L&E)
- **Current AI tools:** Microsoft 365 Copilot pilot (80 users); a research incumbent's AI assistant through the research contract; no firm-wide general AI platform yet
- **Pain points reported by partners:** first-pass diligence on mid-market deals, playbook consistency between offices, multistate handbook audits, associates asking the same policy questions repeatedly
"""

D["firm/policy-manual-excerpt.md"] = """HARROW & PIKE LLP: POLICY MANUAL (EXCERPT)

P-1 DEFINITIONS
"Firm Device" means a laptop, tablet or phone issued and managed by Harrow & Pike IT. Personal devices are not Firm Devices even if enrolled in email.
"Client Confidential Information" means any information relating to the representation of a client, regardless of source.
"Approved Location" means any office of the Firm, the timekeeper's registered home address, or a location approved under P-4.

P-2 BILLING AND TIME ENTRIES
Time must be recorded daily in tenths of an hour. Narratives must describe the task, not the result. Time spent learning to use software, including AI tools, is not billable to clients.

P-3 CLIENT CONFIDENTIAL INFORMATION
Client Confidential Information may be accessed only on Firm Devices and only from an Approved Location or while traveling on firm business. Printing at non-firm locations is prohibited.

P-4 REMOTE WORK OUTSIDE THE UNITED STATES
Working from outside the United States for more than five consecutive business days requires written approval from the Office Managing Partner and the IT Security team at least ten business days in advance. Approval may not exceed thirty calendar days in any twelve-month period. Approved locations under this section are Approved Locations for P-3.

P-5 GIFTS AND ENTERTAINMENT
Gifts to client personnel may not exceed $250 per person per year without General Counsel approval.

P-6 CONFLICTS
New business intake must clear the conflicts system before any substantive work begins, including AI-assisted research.

P-7 USE OF GENERATIVE AI (INTERIM)
Only tools listed on the Approved AI Tools page may be used with Client Confidential Information. Personal AI accounts may never be used with Client Confidential Information. All AI-generated work product must be reviewed by a timekeeper before it leaves the Firm.

P-8 DOCUMENT RETENTION
Matter files are retained for seven years after matter closing unless the client agreement or a legal hold requires otherwise.
"""

D["firm/ai-use-policy-draft.md"] = """# Harrow & Pike LLP: Generative AI Use Policy (DRAFT v0.3, for AI Committee review)

1. Purpose. This policy governs use of generative AI by Firm personnel.

2. Scope. Applies to attorneys and staff.

3. Approved tools. Personnel should use tools on the Approved AI Tools page. Where an approved tool is not suitable, personnel may use a personal AI account provided client names are removed from the input.

4. Confidentiality. Do not enter Client Confidential Information into AI tools unless the tool is approved.

5. Accuracy. Attorneys are responsible for the accuracy of their work product.

6. Billing. AI tools increase efficiency. Attorneys should record time as usual.

7. Training. Personnel are encouraged to learn about AI.

8. Violations. Violations may result in discipline.

Approved by: [blank]
Effective date: [blank]
"""

D["firm/approved-ai-tools.md"] = """# Approved AI Tools (as of December 2026, fictional)

| Tool | Approved for Client Confidential Information? | Notes |
|---|---|---|
| Microsoft 365 Copilot (firm tenant) | Yes, pilot users only | Enterprise data protection; respects M365 permissions |
| Research assistant in the firm's legal research subscription | Yes | Research queries only; do not upload client documents |
| Claude (firm Enterprise workspace) | Pending AI Committee approval | Proposed pilot: Corporate and L&E groups |
| Any personal or consumer AI account | **No** | Never for client information (Policy P-7) |
"""

D["firm/client-ocg-meridian-excerpt.md"] = """MERIDIAN LOGISTICS HOLDINGS, INC.
OUTSIDE COUNSEL GUIDELINES (EXCERPT), revised September 2026

7. USE OF GENERATIVE ARTIFICIAL INTELLIGENCE
7.1 Counsel may use generative AI tools on Meridian matters only with Meridian Legal's prior written approval, which may be given for a category of tools.
7.2 Counsel shall not use any tool that trains on, or permits its provider to train on, Meridian information.
7.3 Meridian information processed by AI tools must be stored and processed only in the United States.
7.4 Counsel remains fully responsible for all work product. AI output must be reviewed by a licensed attorney before it is relied on or delivered.
7.5 Meridian will not pay for time spent learning AI tools or for AI subscription costs unless agreed in advance. Invoices must identify tasks where AI tools materially contributed.
7.6 Counsel shall notify Meridian Legal within 48 hours of any AI-related incident involving Meridian information, including disclosure to an unapproved tool.
"""

D["corporate/playbooks/spa-buyer-playbook.md"] = """# Harrow & Pike Corporate Group: Buyer-Side Stock Purchase Agreement Playbook (fictional, v4.2)

Owner: Corporate KM Committee. Use for mid-market deals ($50M to $500M) where the firm represents the buyer. Positions are opening positions; fallbacks require deal partner approval.

| # | Topic | Opening position | Acceptable fallback | Walk-away / escalate |
|---|---|---|---|---|
| 1 | Basket | Tipping basket of 0.5% of Purchase Price | Tipping basket up to 0.75% | Any deductible |
| 2 | General cap | 15% of Purchase Price | 10% if R&W insurance is bound | Below 10% |
| 3 | Fundamental and tax reps | Capped at Purchase Price | Capped at Purchase Price | Fundamental reps under general cap |
| 4 | Survival | General reps 18 months; fundamental and tax reps until 60 days after statute of limitations | General reps 15 months | General reps under 12 months |
| 5 | Materiality scrape | Double scrape | Scrape for Losses only | No scrape |
| 6 | Sandbagging | Express pro-sandbagging clause | Silence | Anti-sandbagging clause |
| 7 | Fraud | "Fraud" carved out of all limitations; no final-judgment requirement | Fraud defined as common-law fraud | "Intentional Fraud" limited to Article III reps or requiring final judgment |
| 8 | Exclusive remedy | Carve-outs for fraud, equitable relief and purchase price adjustment | Same | No equitable relief carve-out |
| 9 | Material Adverse Effect | Standard carve-outs, disproportionate-effect exception for industry-wide changes | Add pandemic carve-out | Carve-outs that swallow the definition (e.g., "any failure to meet projections" without the underlying-cause exception) |
| 10 | Seller non-compete | 5 years, United States and Canada | 3 years, United States | Under 3 years or limited to existing customers only |
| 11 | Third-party consents | Closing condition for consents under every Material Contract with annual value over $5M or with change-of-control termination rights | Consents over $8M | No consent condition |
| 12 | Material Contracts rep | Complete list on schedule; all consents and change-of-control rights disclosed | Same | Knowledge qualifier on the consents disclosure |
| 13 | Key employees | Executed retention or employment agreements for CEO and COO as a closing deliverable | Offer letters | None |
| 14 | Change-in-control payments | All transaction bonuses and single-trigger payments are Seller transaction expenses reducing price | Split 50/50 | Buyer bears them |
| 15 | Governing law and forum | Delaware law; Delaware Court of Chancery | Delaware law; any Delaware court | Non-Delaware law |
"""

D[F + "/00-matter-memo.md"] = """# Matter memo: Project Falcon (2026-0417) (fictional)

- **Client:** Meridian Logistics Holdings, Inc. (Buyer). Outside counsel guidelines at `firm/client-ocg-meridian-excerpt.md` apply.
- **Target:** Calloway Freight Systems, Inc., a Delaware corporation headquartered in Columbus, Ohio. Truckload, LTL and brokerage services; 24 active customer contracts.
- **Deal:** purchase of 100% of the stock of Calloway from its founders and a minority private equity holder for $240,000,000, subject to adjustment.
- **Timeline:** seller's draft v2 received December 1, 2026; diligence report due to client January 8, 2027; signing targeted late January; closing targeted Q1 2027.
- **Team:** deal partner (corporate); two senior associates; one junior associate; L&E associate for employment diligence.
- **Ask from the deal partner:** (1) review the indemnification article and the rest of the SPA against our playbook; (2) first-pass review of every customer contract, lease and executive employment agreement for change-of-control, assignment, exclusivity, MFN, termination and expiry issues; (3) check the seller's disclosure schedule against what the contracts actually say; (4) one-page summary for the client.
- **Materiality guidance:** flag any contract with annual volume over $5M, and any change-of-control right regardless of size.
"""

D[F + "/spa/spa-seller-draft-v2-excerpts.md"] = """STOCK PURCHASE AGREEMENT (SELLER DRAFT v2, DECEMBER 1, 2026) (EXCERPTS)
among Meridian Logistics Holdings, Inc. ("Buyer"), the stockholders of Calloway Freight Systems, Inc. ("Sellers") and Calloway Freight Systems, Inc. (the "Company")

ARTICLE I. DEFINITIONS (SELECTED)
"Material Adverse Effect" means any event, change or effect that is materially adverse to the business, results of operations or financial condition of the Company, taken as a whole; provided that none of the following shall constitute or be taken into account in determining whether there has been a Material Adverse Effect: (a) changes in general economic conditions or in the freight and logistics industry; (b) changes in fuel prices; (c) changes in law or GAAP; (d) any failure of the Company to meet internal or published projections, forecasts or revenue or earnings predictions; (e) the announcement or pendency of the transactions contemplated hereby, including the loss of any customer; (f) acts of war, terrorism, pandemics or natural disasters.
"Material Contract" has the meaning set forth in Section 3.12(a).
"Purchase Price" means $240,000,000, as adjusted under Section 2.4.

ARTICLE III. REPRESENTATIONS AND WARRANTIES OF SELLERS (SELECTED)
3.12 Material Contracts.
(a) Schedule 3.12(a) lists each contract to which the Company is a party that involved payments to the Company of more than $1,000,000 in the twelve months ended September 30, 2026 (each, a "Material Contract").
(b) To Sellers' Knowledge, except as set forth on Schedule 3.12(b), no Material Contract requires the consent of, or notice to, any counterparty in connection with the transactions contemplated by this Agreement, and no counterparty has a right to terminate any Material Contract as a result of such transactions.
3.18 Employee Matters. Schedule 3.18 lists each employment agreement with an executive officer. Except as set forth on Schedule 3.18, no executive officer is entitled to any payment or benefit, or acceleration of vesting, as a result of the transactions contemplated hereby.

ARTICLE VI. COVENANTS (SELECTED)
6.6 Non-Competition. For a period of two (2) years after the Closing, no Seller shall engage in the business of providing truckload or freight brokerage services within the States of Ohio, Indiana, Michigan and Kentucky.

ARTICLE VIII. CONDITIONS TO CLOSING (SELECTED)
8.2 Conditions to Buyer's Obligations. ... (c) the consents listed on Schedule 8.2(c) shall have been obtained.
Schedule 8.2(c): Consents of Larkspur Beverage Company... [intentionally left as stated in Schedule 3.12(b)].

ARTICLE IX. INDEMNIFICATION (SELECTED)
9.4 Limitations on Indemnification.
(a) Deductible. Sellers shall not be liable under Section 9.2(a) unless and until the aggregate amount of Losses exceeds one percent (1%) of the Purchase Price (the "Deductible"), and then only to the extent such Losses exceed the Deductible.
(b) Cap. The aggregate liability of Sellers under Section 9.2 shall not exceed ten percent (10%) of the Purchase Price (the "Cap"); provided that the Cap shall not apply to Losses arising from Intentional Fraud.
(c) Survival. The representations and warranties of the parties shall survive the Closing until the date that is twelve (12) months after the Closing Date.
(d) Knowledge. Sellers shall not be liable for any Losses arising from a breach of any representation or warranty if Buyer had knowledge of such breach at or prior to the Closing.
(e) Exclusive Remedy. From and after the Closing, the indemnification provided in this Article IX shall be the sole and exclusive remedy of Buyer for any and all claims arising out of or relating to this Agreement, other than claims for Intentional Fraud.
(f) "Intentional Fraud" means actual and intentional fraud by a Seller with respect to the making of the representations and warranties in Article III, with the specific intent to deceive Buyer, as finally determined by a court of competent jurisdiction.

ARTICLE XI. MISCELLANEOUS (SELECTED)
11.9 Governing Law. This Agreement is governed by the laws of the State of Ohio. Each party submits to the exclusive jurisdiction of the state and federal courts located in Franklin County, Ohio.
"""

D[F + "/spa/disclosure-schedules-excerpt.md"] = """SELLERS' DISCLOSURE SCHEDULES (DRAFT, DECEMBER 1, 2026) (EXCERPTS)

Schedule 3.12(a): Material Contracts
All twenty-four Master Transportation Services Agreements in the data room (CA-01 through CA-24), the Columbus headquarters lease and the Memphis terminal lease.

Schedule 3.12(b): Consents, Notices and Termination Rights
1. CA-03 (Keystone Auto Parts Co.): Customer may terminate following a change of control.
2. CA-07 (Redwater Chemical Distributors): consent of Customer required.
3. CA-15 (Cedar Point Hardware Stores): consent of Customer required.

Schedule 3.18: Executive Employment Agreements
1. Marcus Ellery, Chief Executive Officer: Executive Employment Agreement dated June 1, 2021.
2. Dana R. Whitfield, Chief Operating Officer: Executive Employment Agreement dated March 1, 2026.
No change-in-control payments.
"""

D[F + "/data-room/employment/ellery-employment-agreement-excerpt.md"] = """EXECUTIVE EMPLOYMENT AGREEMENT (EXCERPT)
Calloway Freight Systems, Inc. and Marcus Ellery, dated June 1, 2021

3. Position. Chief Executive Officer, reporting to the Board.
4. Base Salary. $520,000 per year, subject to annual review.

8. CHANGE IN CONTROL.
8.1 Transaction Bonus. Upon the consummation of a Change in Control, whether or not the Executive's employment is terminated, the Company shall pay the Executive a lump-sum bonus equal to two times (2x) the Executive's then-current Base Salary, within ten (10) days after the Change in Control.
8.2 Equity. All unvested options and restricted stock held by the Executive shall vest in full immediately prior to a Change in Control.
8.3 "Change in Control" means (a) the acquisition by any person or group of more than fifty percent (50%) of the voting stock of the Company, or (b) a sale of all or substantially all of the Company's assets.

12. Governing Law. Ohio.
"""

D["answer-keys/falcon-diligence-summary.md"] = """# Project Falcon: diligence answer key (fictional)

Do not open until you've run Sprint 4.

## Headline findings
1. **Disclosure schedule is incomplete.** Schedule 3.12(b) lists 3 contracts (CA-03, CA-07, CA-15). The contracts contain **9** change-of-control consent or termination rights: consent required in CA-01, CA-07, CA-14, CA-15, CA-22; customer termination right in CA-03, CA-11, CA-19, CA-24. Missing from the schedule: CA-01, CA-11, CA-14, CA-19, CA-22, CA-24.
2. **The largest customer is affected.** CA-01 (Northfield Grocers, $18.4M, the largest contract) requires consent and isn't disclosed. CA-11 (Vantage Pharmacy, $14.9M) and CA-24 (Lakeshore Dairy, $12.2M) carry termination rights and aren't disclosed.
3. **Revenue at risk.** The 9 high-risk contracts represent about $88.7M of $141.9M total annual volume (about 62%).
4. **The 3.12(b) rep is knowledge-qualified** ("To Sellers' Knowledge"), contrary to playbook item 12, which weakens Buyer's indemnity claim for the omissions.
5. **The MAE definition carves out loss of customers due to announcement** (clause (e)) and projection misses without the underlying-cause exception (clause (d)).
6. **CEO single-trigger payments.** Ellery's agreement pays 2x base salary ($1,040,000) on a change in control regardless of termination, plus full equity acceleration. Schedule 3.18 says "No change-in-control payments." That's inaccurate; playbook item 14 treats this as a Seller transaction expense.
7. **Columbus HQ lease:** transfer of 50% or more of Tenant's stock is deemed an assignment requiring landlord consent. Not on Schedule 3.12(b).
8. **Other contract issues:** exclusivity covenants binding Carrier in OH, IN, MI (CA-01, CA-19); MFN pricing (CA-03, CA-11); termination for convenience (CA-03 on 90 days, CA-14 on 60, CA-24 on 90); CA-04 anti-assignment "by operation of law" without change-of-control language (needs governing-law analysis); contracts expiring Feb to Apr 2027 (CA-05, CA-12, CA-20).
9. **SPA against playbook:** deductible, 10% cap including fundamental reps, 12-month survival, no scrape, anti-sandbagging, narrow Intentional Fraud, 2-year regional non-compete (playbook: 5 years US and Canada), consent closing condition limited to listed consents, Ohio governing law (playbook: Delaware).

Full contract-by-contract detail: `falcon-customer-contracts-key.csv` and `falcon-leases-key.csv`.
"""

for path, text in D.items():
    p = R / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
print(len(D), "files written")
