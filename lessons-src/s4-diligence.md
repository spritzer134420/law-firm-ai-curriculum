id: s4
page_title: Sprint 4 Due Diligence at Scale
kicker: Build sprint, session 4 of 5
labels: Briefing,Reference,Check,Build
title: Due diligence at scale
lede: Run the diligence agent across the whole Project Falcon data room, reconcile its findings with the seller's disclosure schedule, measure recall and precision against the key, and draft the client summary.
minutes: 4,6,4,45
podcast_title: the data room in an afternoon
podcast_point: What changes when an agent reviews every document, why the disclosure schedule is the real target, and how to report findings a client can act on.
guide_point: The workflow, the reconciliation logic, the measures and the client memo structure.
lab_title: run, reconcile, measure and report
lab_point: Review 28 documents with the diligence skill, compare to Schedules 3.12(b) and 3.18, score your results against the key, and draft the client summary.
lab_needs: Claude Code and the Sprint 1 workspace | The hp-contract-diligence skill | About 45 minutes
pad: {"type":"flow","h":"Diligence at scale","title":"From data room to client summary","items":[["Review","Every contract, lease and executive agreement, one tracker row each"],["Reconcile","Tracker versus Schedules 3.12(b) and 3.18"],["Prioritize","High-risk items by value"],["Measure","Recall and precision against the key"],["Report","One-page client summary, quoted and cited"]],"hot":[1],"note":"Finding issues is the agent's job. Finding what the seller didn't disclose is the lawyer's win."}

===PODCAST
## Briefing
This is the session the whole course has been building toward. You have a data room with twenty-four customer contracts, two leases and two executive employment agreements, a seller's disclosure schedule and a diligence skill. An agent can review every document in the time it takes to get coffee. What matters is what you do with the result.

The real target isn't the tracker; it's the gap between what the contracts say and what the seller disclosed. Schedule 3.12(b) lists the contracts that need consent or give termination rights on a change of control. Schedule 3.18 says there are no change-in-control payments to executives. Your agent's job is to read every document; your job is to reconcile its findings with those schedules. Discrepancies become negotiating leverage: closing conditions, special indemnities, price.

You'll measure the run the way Lesson 13 taught. Recall on high-risk contracts is the number to watch, because a missed consent right is the failure that reaches signing. Precision tells you how much reviewer time the false alarms cost.

And you'll finish with a one-page client summary. Clients don't want twenty-eight rows; they want the five findings that change the deal, with the revenue at stake and what you recommend. Every finding should be quoted and cited, so the deal partner can verify it in seconds.

A practical note: twenty-eight documents is a lot of reading, so it will use a good share of your plan's usage. Running it in batches is fine.

===GUIDE
### The workflow

| Step | Output | Check |
|---|---|---|
| Review | `work-product/falcon-tracker.csv`, 28 rows | Spot-check 5 rows |
| Reconcile | `work-product/falcon-schedule-gaps.md` | Every High item is either on Schedule 3.12(b) or listed as a gap |
| Prioritize | High-risk list sorted by annual volume | Largest customers first |
| Measure | Recall and precision for High risk | Against `answer-keys/falcon-customer-contracts-key.csv` |
| Report | `work-product/falcon-client-summary.md` | One page, conclusion first |

### Reconciliation logic
- Contract has a consent or termination right on change of control, and it's on Schedule 3.12(b): disclosed.
- Contract has such a right and it's not on the schedule: **disclosure gap**.
- Schedule lists a right the contract doesn't contain: **over-disclosure** (rare; check).
- Executive agreement has change-in-control payments, and Schedule 3.18 says none: **inaccurate schedule**.

### Client summary structure
1. Bottom line in two sentences
2. Top findings, each with the contract, the quoted clause and the annual volume at stake
3. Disclosure gaps and what to ask the seller for
4. Recommended SPA changes (closing conditions, special indemnity, treatment of CIC payments)
5. Method note: AI-assisted first pass, lawyer-reviewed findings

===QUIZ
? What's the real target of the diligence run?
+ The gap between what the contracts say and what the seller disclosed in its schedules
- The number of documents reviewed
- The length of the tracker
- The time the agent took
= Disclosure gaps become leverage in negotiation.

? A contract requires customer consent on a change of control but isn't on Schedule 3.12(b). What is it?
- Over-disclosure
+ A disclosure gap
- Not an issue in a stock deal
- A drafting error in the contract
= Undisclosed consent rights are the central finding.

? Why is recall on High-risk contracts the key measure?
- It's easier to calculate
+ A missed consent or termination right can reach signing unnoticed
- Precision doesn't matter
- Clients only read recall numbers
= Misses cost the client; false alarms cost reviewer time.

? Schedule 3.18 says there are no change-in-control payments. The CEO's agreement pays two times salary on a change in control. What should the summary recommend?
+ Correct the schedule and treat the payment as a Seller transaction expense under the playbook
- Ignore it as immaterial
- Ask the CEO to waive it before telling the client
- Delete it from the tracker
= Inaccurate schedules and CIC payments go to price and indemnity.

? What belongs in the client summary's method note?
- Nothing; clients shouldn't know AI was used
+ That an AI-assisted first pass was used and findings were reviewed by lawyers, consistent with client guidelines
- The model's token count
- The full tracker
= Transparency matches Opinion 512 communication duties and OCGs like Meridian's.

===LAB
### 1. Run the review {15 min}
Start Claude Code in `hp-workspace`. Remove any `.claude/settings.json` deny rule from Sprint 1 first if it blocks folders you need.

```prompt Review the data room
/hp-contract-diligence Review every document in corporate/matters/2026-0417-project-falcon/data-room/ (24 customer contracts, 2 leases, 2 executive employment agreements). For employment agreements, record change-in-control payments, acceleration and triggers in the notes. Write one row per document to work-product/falcon-tracker.csv. Use subagents to work in parallel batches if helpful. At the end, list every High-risk document with its annual value, sorted largest first.
```

:::notes How long it took, and anything it asked you to approve

### 2. Reconcile with the schedules {8 min}
```prompt Reconcile
Compare work-product/falcon-tracker.csv with corporate/matters/2026-0417-project-falcon/spa/disclosure-schedules-excerpt.md. Write work-product/falcon-schedule-gaps.md with three sections: (1) change-of-control consents and termination rights in the contracts but missing from Schedule 3.12(b), with quoted clauses and annual values; (2) anything on the schedule not supported by the contracts; (3) whether Schedule 3.18's "No change-in-control payments" is accurate, quoting the executive agreements.
```

:::key the reconciliation
Missing from Schedule 3.12(b): CA-01 (consent; $18.4M, the largest contract), CA-11 (termination; $14.9M), CA-14 (consent; $8.8M), CA-19 (termination; $6.9M), CA-22 (consent; $2.6M), CA-24 (termination; $12.2M), plus the Columbus HQ lease, where a transfer of 50% or more of Tenant's stock is deemed an assignment. Correctly disclosed: CA-03, CA-07, CA-15. Schedule 3.18 is inaccurate: Ellery's agreement pays 2x base salary ($1,040,000) on a change in control whether or not he's terminated, plus full equity acceleration.
:::

:::notes Gaps your run found and missed

### 3. Measure {8 min}
Compare your tracker with `answer-keys/falcon-customer-contracts-key.csv` (in your original lab files). Count for the 24 customer contracts:

- Real High-risk contracts: 9
- High-risk contracts your tracker rated High (true positives)
- Total contracts your tracker rated High

Recall = true positives ÷ 9. Precision = true positives ÷ total rated High.

:::notes Your recall and precision, and every missed High-risk contract

### 4. Draft the client summary {12 min}
```prompt Client summary
Draft work-product/falcon-client-summary.md, a one-page summary for Meridian Logistics Holdings' general counsel, using the tracker and the schedule gaps file. Structure: bottom line in two sentences; top five findings, each with the contract, the quoted clause and annual volume at stake; disclosure gaps and what we will ask Sellers to provide; recommended SPA changes (consents as a closing condition, a special indemnity for undisclosed consents, correction of Schedules 3.12(b) and 3.18, treatment of the CEO's change-in-control payment); and a one-line method note stating that an AI-assisted first pass was reviewed by Harrow & Pike attorneys. Plain, direct language.
```

Then check the revenue figure it cites: the nine High-risk contracts total about $88.7 million of $141.9 million in annual volume.

:::notes The one finding you'd lead with in a call with the client, and why

### 5. Reflect {2 min}
Under Meridian's OCG, what would the firm need before running this exact workflow on the real data room?

:::notes Your answer
:::key the OCG checklist
Meridian Legal's prior written approval (7.1); a tool that doesn't train on Meridian information under commercial terms (7.2); U.S.-only processing (7.3); attorney review of all output (7.4); invoice identification of AI-assisted tasks and no billing for tool learning (7.5); and an incident process that meets 48-hour notice (7.6).
:::
