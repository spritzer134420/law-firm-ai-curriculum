id: s3
page_title: Sprint 3 Contract Review Workflow
kicker: Build sprint, session 3 of 5
labels: Briefing,Reference,Check,Build
title: The contract review workflow
lede: Grow the indemnity skill into a full buyer-side SPA review against all fifteen playbook items, run it on the Project Falcon seller draft, and test it before the deal partner sees a word.
minutes: 4,6,4,45
podcast_title: from one clause to the whole agreement
podcast_point: How a narrow skill becomes a full review workflow, and why definitions and cross-references are where SPA reviews go wrong.
guide_point: The structure of the full-SPA skill, the definitions step, and the outputs the deal partner expects.
lab_title: build and test the SPA review skill
lab_point: Write hp-spa-review, run it in Claude Code on the Falcon seller draft, check it against the answer key and the test set, and produce the partner email.
lab_needs: Claude Code and the Sprint 1 workspace | Your hp-indemnity-review skill | About 45 minutes
pad: {"type":"flow","h":"The SPA review workflow","title":"What the skill does, step by step","items":[["Load playbook","All 15 items, opening to walk-away"],["Find definitions","MAE, Material Contract, Intentional Fraud"],["Quote first","Exact language for each item"],["Classify","Opening, fallback, beyond walk-away, not addressed"],["Redline","Proposed language for each gap"],["Partner email","Five lines, worst issues first"]],"hot":[1],"note":"Definitions are where reviews go wrong. Make finding them a step."}

===PODCAST
## Briefing
In Lesson 8 you built a skill for one article of the agreement. Today you'll grow it to cover the whole seller draft against all fifteen items in Harrow & Pike's playbook: basket, cap, survival, scrape, sandbagging, fraud and exclusive remedy, plus the Material Adverse Effect definition, the seller non-compete, consents, the Material Contracts rep, key employees, change-in-control payments and governing law.

The hard part of a full agreement isn't length. It's that meaning lives in definitions and cross-references. In the Falcon draft, “Intentional Fraud” is defined in one section and used in two others. The Material Adverse Effect definition hides two carve-outs a buyer should resist. And the Material Contracts representation says “to Sellers' knowledge,” which quietly shifts risk to your client. A review that reads clause by clause without resolving definitions will miss exactly the issues a partner cares about. So the skill makes finding and quoting definitions an explicit step.

You'll run the skill in Claude Code against the seller draft in your workspace, write the issues table to work-product, and then test it. Two tests: the full-agreement answer key from the diligence summary, and the five indemnity test cases, which check that expanding the skill didn't break the part that already worked. That's regression testing from Lesson 13, applied to your own work.

The last output is the one a deal partner actually reads: a five-line email, worst issues first. If the skill can't produce a good one, it isn't finished.

===GUIDE
### Skill structure for a full-agreement review

| Section of SKILL.md | Contents |
|---|---|
| Description | Buyer-side SPA or APA review against the firm playbook; triggers on “review the SPA,” “mark up the purchase agreement,” “issues list” |
| Steps | Load playbook; resolve definitions; quote first; classify; redline; partner email |
| Classification | Meets opening / Within fallback (partner approval) / Beyond walk-away / Not addressed |
| Output 1 | Issues table: # | Item | Section | Quoted language | Playbook position | Status | Proposed redline | Risk |
| Output 2 | Partner email, five lines, worst first |
| Rules | Quote exactly; use only the playbook; flag knowledge qualifiers; don't invent issues |
| Reference | `reference/playbook.md` (all 15 items) |

### Definitions worth forcing into the steps

| Defined term | Why it matters in Falcon |
|---|---|
| Intentional Fraud | Narrows the fraud carve-out to Article III, specific intent, final judgment |
| Material Adverse Effect | Carve-outs (d) and (e) shift customer-loss and projection risk to the buyer |
| Material Contract | Threshold drives what the consents rep and closing condition cover |
| Purchase Price | Base for basket and cap calculations |

### What “done” means
- All findings in the answer key's item 9 list, plus the MAE and knowledge-qualifier points.
- No invented issues on the buyer-friendly test case.
- A partner email you'd send without editing more than one line.

===QUIZ
? Why make “find and quote definitions” an explicit step?
+ Key issues hide in defined terms used across sections, such as Intentional Fraud and the MAE carve-outs
- Definitions are always at the end
- The playbook requires alphabetical order
- It shortens the output
= Clause-by-clause reading without definitions misses the issues partners care most about.

? The Material Contracts rep says “to Sellers' Knowledge.” Why flag it?
- It's a typo
+ It weakens the buyer's indemnity claim for undisclosed consents, contrary to playbook item 12
- Knowledge qualifiers are illegal
- It only matters for asset deals
= Knowledge qualifiers shift risk to the buyer.

? Why re-run the five indemnity test cases after expanding the skill?
- They're required by the playbook
+ Regression testing: to confirm the expansion didn't break what already worked
- To make the output longer
- To train the model
= Every change can break something; tests catch it.

? Which governing-law finding should the skill report for Falcon?
- Delaware law, matching the playbook
+ Ohio law and Franklin County courts, against the playbook's Delaware position
- No governing law clause
- New York law
= The seller draft's 11.9 chooses Ohio; the playbook wants Delaware.

? What's the final test of whether the skill is finished?
- It produces a long table
+ The partner email is good enough to send with minimal editing, and the test cases pass
- It runs without errors once
- It uses every playbook item in the email
= The output the partner reads defines usefulness.

===LAB
### 1. Write hp-spa-review {15 min}
Copy your `hp-indemnity-review` folder in `~/.claude/skills/` to a new folder named `hp-spa-review`. Edit its SKILL.md:

- Change `name:` to `hp-spa-review` and rewrite the description for full-agreement review.
- Replace the steps with the six in the reference above, including “resolve and quote definitions.”
- Update the output to the issues table plus the partner email.
- Make sure `reference/playbook.md` is the full 15-item playbook.

```prompt Ask Claude to critique your SKILL.md first
Here's a SKILL.md for a buyer-side SPA review skill. Critique it as a senior M&A partner and a prompt engineer: what will it miss, where is it ambiguous, and is the description likely to trigger correctly? Suggest specific edits, not a rewrite.

[paste your SKILL.md]
```

:::notes The edits you accepted

### 2. Run it on the seller draft {10 min}
Start Claude Code in `hp-workspace` and run:

```prompt Run the review
/hp-spa-review Review corporate/matters/2026-0417-project-falcon/spa/spa-seller-draft-v2-excerpts.md against the playbook. Write the issues table to work-product/falcon-spa-issues.md and the partner email to work-product/falcon-partner-email.md.
```

### 3. Check against the answer key {10 min}
Open `answer-keys/falcon-diligence-summary.md` in your original lab files (not the workspace) and compare items 4, 5, 6 and 9 with your issues table.

:::key what the full review should catch
Indemnity: deductible, 10% cap with fundamental reps under it, 12-month survival, no scrape, anti-sandbagging, narrow Intentional Fraud, thin exclusive-remedy carve-outs. Beyond the indemnity article: MAE carve-outs (d) projections without the underlying-cause exception and (e) loss of customers on announcement; the knowledge qualifier in 3.12(b); 2-year, four-state seller non-compete against 5 years US and Canada; consents closing condition limited to scheduled consents; Schedule 3.18's “no change-in-control payments” statement, which Sprint 4 will show is false; Ohio governing law against Delaware.
:::

:::notes Findings missed, and the step you'd change to catch them

### 4. Regression test {6 min}
Run the skill on Case B and Case E from `evals/indemnity-review-test-set.md`. Case B should produce three findings: sandbagging not addressed, Fraud under the Purchase Price cap, and no fraud carve-out from survival, with no other departures. Case E should flag fraud subject to the cap as High.

:::notes Pass or fail on each case

### 5. Polish the partner email {4 min}
Open `work-product/falcon-partner-email.md`. Edit it until you'd send it. Count your edits.

:::notes Number of lines you changed, and the change you'd make to the skill so you don't have to next time
