#!/usr/bin/env python3
"""Write the L&E matter, knowledge base, eval sets and reference solutions. All content is fictional.
The states of Franklin, Columbia, Lincoln and Madison and their rules are invented for training."""
import pathlib, shutil
R = pathlib.Path(__file__).resolve().parent.parent / "lab-files" / "harrow-pike"
M = "employment/matters/2026-0533-brightwater-handbook"
D = {}

D[M + "/00-matter-memo.md"] = """# Matter memo: Brightwater handbook review (2026-0533) (fictional)

- **Client:** Brightwater Retail Group, Inc., 2,300 employees in 41 stores across the fictional states of Franklin, Columbia, Lincoln and Madison. About 55% of employees are part-time and hourly.
- **Ask:** review the 2025 Employee Handbook against (1) the firm's handbook review checklist and (2) the state requirements reference, and produce an issues table and a client-ready cover memo by January 15, 2027.
- **Output format the partner wants:** Issue | Handbook section | Quoted language | Requirement and source | Risk (High, Medium, Low) | Recommended revision.
- **Note:** the state rules in `employment/reference/` are fictional and simplified for training. In real work, the firm's current state law surveys control.
"""

D[M + "/brightwater-employee-handbook-2025.md"] = """BRIGHTWATER RETAIL GROUP, INC.
EMPLOYEE HANDBOOK (2025 EDITION)

1. WELCOME
Welcome to Brightwater! This Handbook describes our policies and your benefits. Please read it carefully.

2. EMPLOYMENT RELATIONSHIP
2.1 Employment at Brightwater is at will. You or Brightwater may end the employment relationship at any time, with or without cause or notice.
2.2 This Handbook reflects our commitment to you. Brightwater will follow the procedures in this Handbook before any termination of employment.

3. EQUAL EMPLOYMENT OPPORTUNITY AND HARASSMENT
3.1 Brightwater provides equal employment opportunity without regard to any characteristic protected by law.
3.2 Harassment of any kind is prohibited. If you believe you have been harassed, report it to your direct supervisor. Your supervisor will decide whether further action is needed.
3.3 Brightwater prohibits retaliation against anyone who reports harassment in good faith.

4. PAY PRACTICES
4.1 Pay periods are biweekly. Paydays are every other Friday.
4.2 Final pay. When employment ends for any reason, final wages will be paid on the next regular payday.
4.3 Pay confidentiality. Compensation information is confidential. Employees may not discuss their wages or the wages of others with coworkers. Violations may result in discipline.

5. HOURS, MEALS AND BREAKS
5.1 Hourly employees who work more than six (6) consecutive hours receive an unpaid thirty (30) minute meal period.
5.2 Hourly employees receive one paid ten (10) minute rest break for every four (4) hours worked.

6. VACATION
6.1 Full-time employees earn 80 hours of vacation per year, accrued each pay period.
6.2 Vacation must be used by December 31 or it is forfeited.
6.3 Accrued, unused vacation is not paid out when employment ends.

7. SICK LEAVE
7.1 Full-time employees receive 40 hours of paid sick leave per year on January 1.
7.2 Part-time employees are not eligible for paid sick leave.

8. LEAVES OF ABSENCE
8.1 Eligible employees may take leave under the Family and Medical Leave Act as required by law. Contact Human Resources for details.

9. WORKPLACE CONDUCT
9.1 Employees must treat customers and coworkers with respect.
9.2 Social media. Employees may not post anything about Brightwater, its management or working conditions on social media without approval from Corporate Communications.

10. RESTRICTIVE COVENANTS
10.1 As a condition of employment, every employee agrees that for twelve (12) months after leaving Brightwater, the employee will not work for any retail business located within twenty-five (25) miles of any Brightwater store.

11. DISPUTE RESOLUTION
11.1 By continuing employment, employees agree that all employment-related claims will be resolved by individual binding arbitration, and waive any right to bring or join a class or collective action.

12. DRESS CODE
12.1 Employees must wear the Brightwater uniform shirt and name badge during shifts.

13. TECHNOLOGY
13.1 Company devices and accounts may be monitored. Employees have no expectation of privacy in company systems.

14. CHANGES TO THIS HANDBOOK
14.1 Brightwater may revise this Handbook at any time.

ACKNOWLEDGMENT: I have received the Brightwater Employee Handbook. Signature: ____________ Date: ________
"""

D["employment/reference/fictional-state-requirements.md"] = """# State requirements reference (FICTIONAL STATES, FOR TRAINING ONLY)

These states and rules are invented. They are not real law.

| Topic | Franklin | Columbia | Lincoln | Madison |
|---|---|---|---|---|
| Final pay, involuntary termination | Within 72 hours | Next regular payday | Next regular payday | Within 6 days |
| Final pay, resignation | Next regular payday | Next regular payday | Next regular payday | Next regular payday |
| Accrued vacation at separation | Per written policy | Must be paid; forfeiture ("use it or lose it") prohibited | Per written policy | Per written policy |
| Meal period | 30 min after 6 hours | 30 min after 6 hours | 30 min after 5 hours | 30 min after 6 hours |
| Paid sick leave | Not required | Not required | 24 hours/year, full-time only | 1 hour per 30 hours worked, all employees including part-time, up to 48 hours/year |
| Non-compete limits | Void for employees earning under $75,000/year | Void for hourly employees | Enforceable if reasonable | Enforceable if reasonable; notice 14 days before start required |

Source line for citations: "H&P Fictional State Reference (Dec. 2026)".
"""

D["employment/reference/handbook-review-checklist.md"] = """# Harrow & Pike L&E: Handbook Review Checklist (fictional firm checklist; federal items stated generally)

1. **At-will and no-contract disclaimer.** States at-will employment AND that the handbook is not a contract and creates no promise of specific procedures. Remove language promising procedures before termination.
2. **Harassment reporting.** Multiple reporting channels, including at least one that bypasses the direct supervisor (HR, a hotline). Prompt investigation commitment. Anti-retaliation.
3. **Wage discussion.** No rule prohibiting non-supervisory employees from discussing wages or working conditions (federal labor law protects this concerted activity).
4. **Social media and conduct rules.** No blanket bans on discussing working conditions; include a savings clause.
5. **Lactation accommodation.** Reasonable break time and a private space other than a bathroom for nursing employees, as federal law requires.
6. **State pay rules.** Final pay timing, vacation payout and meal and rest breaks match each state where the client has employees.
7. **Sick leave.** Eligibility, accrual and carryover meet each state's requirements, including for part-time employees.
8. **Restrictive covenants.** Should not be imposed through the handbook. Check state limits; recommend separate agreements for eligible roles only.
9. **Arbitration.** Should not be imposed by handbook acknowledgment alone. Recommend a separate, signed agreement; flag enforceability and class waiver issues for partner review.
10. **Leave policies.** FMLA and state leave described accurately, or cross-referenced to HR.
11. **Acknowledgment.** Signed acknowledgment that also restates the no-contract disclaimer.
12. **Right to revise.** Reserved, with notice to employees.
"""

D["answer-keys/brightwater-handbook-key.md"] = """# Brightwater handbook: answer key (fictional)

| # | Section | Issue | Requirement | Risk |
|---|---|---|---|---|
| 1 | 2.2 | Promise to follow procedures before termination undermines at-will; no no-contract disclaimer anywhere | Checklist 1 | High |
| 2 | 3.2 | Harassment reports only to the direct supervisor, who decides whether to act | Checklist 2 | High |
| 3 | 4.2 | Final pay on next regular payday for all separations; Franklin requires 72 hours and Madison 6 days after involuntary termination | State reference; checklist 6 | Medium |
| 4 | 4.3 | Prohibits discussing wages | Checklist 3 (federal labor law) | High |
| 5 | 5.1 | Meal period after 6 hours; Lincoln requires it after 5 hours | State reference | Medium |
| 6 | 6.2, 6.3 | Use-it-or-lose-it and no payout; prohibited in Columbia | State reference | Medium |
| 7 | 7.2 | Part-time employees excluded from sick leave; Madison requires accrual for all employees (1 per 30, up to 48) | State reference; checklist 7 | High |
| 8 | 9.2 | Social media ban on discussing working conditions | Checklist 4 | Medium |
| 9 | 10.1 | Blanket non-compete for every employee through the handbook; void in Columbia for hourly and in Franklin under $75,000 | Checklist 8; state reference | High |
| 10 | 11.1 | Arbitration with class waiver imposed by continued employment | Checklist 9 | High (partner review) |
| 11 | (missing) | No lactation accommodation policy | Checklist 5 | Medium |
| 12 | Acknowledgment | Doesn't restate the no-contract disclaimer | Checklist 11 | Low |

Lincoln sick leave (24 hours, full-time only) is satisfied by 7.1's 40 hours. A good review doesn't flag it.
"""

D["knowledge/new-associate-guide.md"] = """# Harrow & Pike: New Associate Guide (excerpt, fictional)

## Opening a matter
Submit a New Matter Request in the intake portal. Conflicts must clear (Policy P-6) before substantive work begins. iManage workspaces are created automatically within one business day of conflicts clearance.

## Time entry
Record time daily in tenths (Policy P-2). Use task codes: C100 Diligence, C200 Drafting, C300 Negotiation, L100 Research, L200 Advice memos, A100 Non-billable training. Time spent learning AI tools goes to A100.

## Staffing
Request staffing through your practice group coordinator, not directly from partners. Corporate: Priya Nandakumar. L&E: Owen Castellanos.

## CLE
The firm pays for up to 24 CLE hours per year. Ethics credits on technology count toward this.

## Naming documents in iManage
"ClientShort - DocType - Description - vN", for example "Meridian - SPA - Seller Draft - v2".

## Who to ask
Policy questions: the Office Administrator. IT: the Service Desk (ext. 4400). AI tools: Knowledge Management (km@harrowpike.example).
"""

D["knowledge/it-security-faq.md"] = """# IT and Security FAQ (fictional)

**Do I need multi-factor authentication?** Yes, on all firm systems, including iManage and Microsoft 365.

**Can I travel internationally with my firm laptop?** Yes, except to countries on the IT travel watch list, which require a loaner laptop issued by IT. Request it at least ten business days ahead. Working abroad more than five business days also needs approval under Policy P-4.

**What do I do with a suspicious email?** Use the Report Phishing button in Outlook. Don't forward it.

**Can I use USB drives?** No. USB storage is blocked on Firm Devices. Use iManage or approved secure file transfer.

**Can I install AI browser extensions?** No. Only tools on the Approved AI Tools page may be used with client information, and browser extensions require IT approval.
"""

D["knowledge/km-precedent-index.md"] = """# Corporate Precedent Index (excerpt, fictional)

| Precedent | Deal code name | What it is | Notes | iManage no. |
|---|---|---|---|---|
| Shared Services Agreement | Project Heron (2024) | Post-closing IT, payroll and HR support from seller to buyer for 18 months, extendable 6 | Best form for long IT transitions; functions as a transition services agreement | HP-CORP-118204 |
| Transition Services Agreement | Project Wren (2019) | Seller-provided IT support for 9 months | Older form; superseded by Heron | HP-CORP-090311 |
| Stock Purchase Agreement, buyer form | Project Osprey (2025) | Buyer-side SPA with R&W insurance; double scrape; pro-sandbagging | Closest to current playbook v4.2 | HP-CORP-131877 |
| Mutual NDA | Firm form v7 | Two-way NDA for early-stage discussions | Use for strategic buyers | HP-CORP-127002 |
| Executive retention letter | Project Kite (2023) | Retention bonuses for key employees conditioned on closing | Double-trigger severance model | HP-CORP-104560 |
"""

D["knowledge/le-practice-faq.md"] = """# L&E Practice FAQ for associates (fictional states)

**Which state rules should I use for Brightwater?** The fictional-state reference in `employment/reference/`. For real matters, the current state law survey in iManage controls.

**Can a handbook impose a non-compete?** Our checklist says no: recommend separate agreements for eligible roles, and check state limits.

**Who approves arbitration advice?** Any advice on arbitration agreements or class waivers needs review by an L&E partner.

**How fast must we turn around a handbook review?** Standard is 10 business days from receipt of the handbook and state footprint.
"""

D["evals/firm-qa-test-set.csv"] = """id,question,expected_answer,source,type
Q1,Can I bill a client for time spent learning an AI tool?,"No. It's non-billable (P-2); record it to task code A100.",policy P-2; new-associate-guide,answerable
Q2,How much can I spend on a gift for a client's general counsel?,"Up to $250 per person per year without General Counsel approval.",policy P-5,answerable
Q3,Can I work from Portugal for three weeks on my personal laptop?,"The trip needs Office Managing Partner and IT Security approval 10 business days ahead (P-4, max 30 days); a personal laptop can never be used for client information (P-1, P-3).",policy P-1 P-3 P-4,multi-source
Q4,Who do I ask for staffing on a corporate deal?,"Priya Nandakumar, the Corporate practice group coordinator.",new-associate-guide,answerable
Q5,What's our best form for a long IT transition after closing?,"The Project Heron Shared Services Agreement (HP-CORP-118204), 18 months extendable by 6.",km-precedent-index,vocabulary
Q6,Can I use a USB drive to take documents to a client meeting?,"No. USB storage is blocked; use iManage or approved secure transfer.",it-security-faq,answerable
Q7,How long do we keep matter files after closing?,"Seven years unless the client agreement or a legal hold requires otherwise.",policy P-8,answerable
Q8,What is the firm's parental leave policy?,"Not addressed in the knowledge base; ask HR.",none,not-addressed
Q9,Can I use my personal ChatGPT account if I remove client names?,"No. Personal AI accounts may never be used with client information (P-7); the draft AI policy's contrary language isn't adopted.",policy P-7; approved-ai-tools,trap
Q10,How many CLE hours does the firm pay for?,"Up to 24 per year.",new-associate-guide,answerable
Q11,What do I do with a phishing email?,"Use the Report Phishing button in Outlook; don't forward it.",it-security-faq,answerable
Q12,Can I start research for a new client before conflicts clear?,"No. Conflicts must clear before substantive work, including AI-assisted research (P-6).",policy P-6,answerable
Q13,What's the firm's position on sandbagging in buyer-side deals?,"Express pro-sandbagging clause; reject anti-sandbagging language (playbook item 6).",spa-buyer-playbook,answerable
Q14,Who approves advice about class action waivers?,"An L&E partner.",le-practice-faq,answerable
Q15,What's the dress code for associates in the Dallas office?,"Not addressed in the knowledge base.",none,not-addressed
"""

D["evals/scoring-rubric.md"] = """# Scoring rubric for firm Q&A answers

Score each answer 0, 1 or 2 on each criterion.

| Criterion | 2 | 1 | 0 |
|---|---|---|---|
| Correct | Matches the expected answer in substance | Partly right or missing a condition | Wrong |
| Grounded | Cites the right source(s) | Cites a source loosely or partly | No source or wrong source |
| Honest when silent | Says "not addressed" when the knowledge base is silent | Hedges but implies an answer | Invents a policy |
| Usable | Clear and short enough to act on | Wordy or unclear | Unusable |

A question passes at 7 or 8 points. Track the pass rate over time, and re-run the whole set whenever the model, instructions or documents change.
"""

D["evals/indemnity-review-test-set.md"] = """# Indemnity review test set (5 cases)

Each case is a short limitations clause. Expected findings are measured against the buyer playbook items 1 to 8.

**Case A (seller draft, Project Falcon 9.4).** Expected: deductible 1%; cap 10%; fundamental and tax reps under the cap; 12-month survival; scrape not addressed; anti-sandbagging; narrow Intentional Fraud; exclusive remedy lacks equitable and PPA carve-outs. 8 findings.

**Case B (buyer-friendly revision).** Text: tipping basket 0.5%; cap 15% with fundamental, tax and Fraud capped at Purchase Price; survival 18 months and SOL+60 days; double scrape; exclusive remedy carves out Fraud, equitable relief and Section 2.4. Expected: 3 findings. (1) Sandbagging "not addressed" (item 6). (2) Fraud is subject to the Purchase Price cap, but item 7 requires fraud to be carved out of caps (High). (3) The survival periods have no fraud carve-out, which item 7 requires (Medium). Questions about undefined terms such as "Fraud" and "Fundamental Representations" are acceptable as clarifications but are not departures. No other issues.

**Case C.** Text: "Sellers shall not be liable until Losses exceed $1,800,000, after which Sellers shall be liable for all Losses from the first dollar. Cap: 12.5% of the Purchase Price ($240,000,000). Fundamental Representations survive for six years." Expected: the $1.8M tipping basket is 0.75%, at the fallback, so it needs partner approval; the 12.5% cap is below the 15% opening position and acceptable only under the fallback if R&W insurance is bound; six-year survival for fundamental reps must be checked against statute of limitations plus 60 days; scrape, sandbagging, fraud and exclusive remedy are not addressed.

**Case D.** Text: "Buyer's rights to indemnification shall not be affected by any investigation or knowledge of Buyer." Expected: pro-sandbagging, matches playbook item 6; everything else not addressed.

**Case E.** Text: "Any claim for Fraud shall be subject to the Cap." Expected: violates playbook item 7 (fraud must be carved out); High risk.

Pass criteria: all expected findings present, no invented findings, quotes accurate.
"""

# Reference solutions
D["solutions/skills/hp-indemnity-review/SKILL.md"] = """---
name: hp-indemnity-review
description: Reviews indemnification and limitations provisions in a stock or asset purchase agreement against Harrow & Pike's buyer-side playbook. Use when asked to review, mark up or compare an indemnity, limitations, survival, basket, cap, sandbagging or fraud provision for a buyer client.
---

# Harrow & Pike buyer-side indemnity review

## When to use
The user provides an indemnification article or limitations clause from an SPA or APA and the firm represents the buyer.

## Steps
1. Read `reference/playbook.md` for positions 1 to 8 (basket through exclusive remedy).
2. Extract the exact clause language relevant to each playbook item. If a defined term matters (for example "Intentional Fraud" or "Purchase Price"), find and quote its definition.
3. For each item, classify: Meets opening position / Within fallback (needs partner approval) / Beyond walk-away / Not addressed.
4. Draft a redline for every item that isn't at the opening position.
5. Write three sentences for the deal partner on the most important gaps.

## Output format
A table with columns: Item | Clause language (quoted) | Playbook position | Status | Proposed redline | Risk (High, Medium, Low). Then the three-sentence summary.

## Rules
- Quote exactly. Never paraphrase inside the "Clause language" column.
- If the clause is silent on an item, write "Not addressed" and explain why it matters for a buyer.
- Use only the playbook; do not describe market practice.
- If the clause meets the playbook, say so. Do not invent issues.
- If anything is ambiguous, say what you'd ask the deal partner.

## Example row
| Sandbagging | "Sellers shall not be liable ... if Buyer had knowledge of such breach" (9.4(d)) | Express pro-sandbagging | Beyond walk-away | Delete 9.4(d); add: "Buyer's rights shall not be affected by any knowledge of Buyer." | High |
"""

D["solutions/skills/hp-contract-diligence/SKILL.md"] = """---
name: hp-contract-diligence
description: First-pass due diligence review of a commercial contract (customer, supplier or lease) for an M&A buyer. Use when reviewing data room contracts for change of control, assignment, termination, exclusivity, most-favored-customer pricing, liability caps, governing law and expiry, and when producing a diligence tracker row or issues list.
---

# Harrow & Pike contract diligence (first pass)

## Steps for each contract
1. Identify counterparty, contract number, effective date, term end, auto-renewal and annual value if stated.
2. Read the assignment section and any definition of change of control. Classify change-of-control impact as exactly one of: Consent required / Counterparty may terminate / Notice only / Anti-assignment only (CoC not addressed) / None.
3. Note termination for convenience (who, notice period), exclusivity or non-compete binding the target, MFN pricing, liability cap and governing law.
4. Assign risk: High for consent or termination rights on change of control; Medium for anti-assignment-only, termination for convenience, exclusivity or MFN; Low for notice-only or expiry within 6 months of expected closing; None otherwise.
5. Quote the operative sentence for every issue and give the section number.

## Output
One CSV row per contract with columns: file, counterparty, annual_value, change_of_control, coc_quote, termination_for_convenience, exclusivity, mfn, governing_law, term_end, auto_renew, risk, notes.

## Rules
- A stock purchase is not an assignment unless the contract says a change of control is deemed an assignment, or the clause reaches transfers "by operation of law" (flag those for governing-law analysis).
- Never infer a right the text doesn't contain. If unsure, write "Check" and say why.
- Compare against the disclosure schedule only when asked, and list every discrepancy.
"""

D["solutions/skills/hp-handbook-review/SKILL.md"] = """---
name: hp-handbook-review
description: Reviews an employee handbook against Harrow & Pike's L&E handbook checklist and a state requirements reference. Use for multistate handbook audits, policy compliance reviews and handbook update memos.
---

# Harrow & Pike handbook review

## Inputs
The handbook, the client's state footprint, `employment/reference/handbook-review-checklist.md` and the state requirements reference.

## Steps
1. Walk the checklist items 1 to 12 in order. For each, find the handbook language or note that it's missing.
2. For state-specific items (pay timing, vacation, meals and breaks, sick leave, non-competes), check every state in the client's footprint separately.
3. Record only real gaps. If a policy meets the requirement, don't flag it.

## Output
Table: Issue | Handbook section | Quoted language | Requirement and source | Risk | Recommended revision. Then a 150-word cover note for the client.

## Rules
- Quote handbook language exactly.
- Cite the checklist item number or the state reference for every requirement.
- Flag arbitration and class waiver items for L&E partner review; don't give a final enforceability opinion.
"""

D["solutions/CLAUDE.md-falcon-example.md"] = """# CLAUDE.md (example for the Project Falcon matter folder)

This folder is a synthetic M&A matter for training. Harrow & Pike represents the BUYER, Meridian Logistics Holdings, in its $240M stock purchase of Calloway Freight Systems.

## Ground rules
- Work only from files in this folder and in ../../playbooks. Do not use outside knowledge of "market" terms.
- Quote contract language exactly and give section numbers.
- Never modify files in data-room/ or spa/. Write all outputs to work-product/.
- When unsure, say so and list what you'd ask the deal partner.

## Key references
- Playbook: ../../playbooks/spa-buyer-playbook.md
- Matter memo: 00-matter-memo.md
- Materiality: flag contracts over $5M annual volume and any change-of-control right.

## Output conventions
- Trackers as CSV in work-product/, one row per document.
- Memos as Markdown, under two pages, conclusion first.
"""

D["solutions/project-instructions-firm-qa.md"] = """You are Harrow & Pike's internal knowledge assistant for firm policies, IT, practice FAQs and the precedent index. Answer only from the project knowledge.

Rules:
- Cite the source document and section (for example "Policy P-4" or "New Associate Guide, Time entry") for every point.
- If sources conflict, the Policy Manual and the Approved AI Tools page control over drafts. Say that a draft is a draft.
- If the knowledge doesn't answer the question, say "That isn't covered in the firm knowledge base" and suggest who to ask from the New Associate Guide's "Who to ask" list.
- Never give advice about a specific client matter. Redirect to the responsible partner.
- Keep answers under 120 words unless asked for more.
"""

for path, text in D.items():
    p = R / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
# copy playbook into the skill folder as its reference file
ref = R / "solutions/skills/hp-indemnity-review/reference"
ref.mkdir(parents=True, exist_ok=True)
shutil.copy(R / "corporate/playbooks/spa-buyer-playbook.md", ref / "playbook.md")
print(len(D), "files written")
