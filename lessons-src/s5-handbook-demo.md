id: s5
page_title: Sprint 5 Handbook Review and Demo
kicker: Build sprint, session 5 of 5
labels: Briefing,Reference,Check,Build
title: L&E handbook review, testing and the final demo
lede: Run the handbook review for Brightwater, measure it against the key, then assemble everything you've built into a ten-minute demonstration for Harrow & Pike's managing partner.
minutes: 4,6,4,45
podcast_title: the last mile is the demo
podcast_point: Why the handbook review is a good L&E pilot, and how to present an AI program to a managing partner so the decision rests on evidence.
guide_point: The handbook workflow, the trap in the test, and the structure of a ten-minute demo.
lab_title: run the review, then rehearse the demo
lab_point: Run hp-handbook-review on the Brightwater handbook, score it against the key, write the client cover memo, and script the demo with your numbers from every sprint session.
lab_needs: Claude Code and the Sprint 1 workspace | The hp-handbook-review skill | Your scores from Sprints 2 to 4
pad: {"type":"check","h":"Your ten-minute demo for the managing partner","items":["**Minute 1:** the problem, in the firm's own words","**Minutes 2 to 3:** firm Q&A, with the test pass rate","**Minutes 4 to 5:** SPA review, with the partner email","**Minutes 6 to 7:** diligence, with recall and the disclosure gaps found","**Minute 8:** handbook review, with recall and the trap it avoided","**Minute 9:** governance: policy, tiers, OCG compliance","**Minute 10:** the decision you're asking for"],"note":"End on a decision, not a feature."}

===PODCAST
## Briefing
Two things today. First, the L&E group gets its workflow. Multistate handbook audits are a strong pilot for an employment practice: every client has a handbook, the work is checklist-driven, it repeats across states, and associates find it tedious. You'll run the handbook review skill on Brightwater's handbook against the firm checklist and the state reference, then measure it against the key.

The key has a trap worth noticing. Brightwater gives full-time employees forty hours of sick leave, which satisfies Lincoln's twenty-four-hour requirement for full-time staff. A sloppy review flags Lincoln anyway, because it pattern-matches “sick leave” to “problem.” Precision matters here too: an issues list padded with non-issues wastes the client's money and the partner's credibility.

The second half is the demo. You've built four working pieces of Harrow & Pike's environment, each tested. Now you need to show them to a managing partner in ten minutes, and the way you do that matters as much as the technology. Lead with the firm's own problem in partners' words. Show each workflow briefly on synthetic matters, and put the measurement next to it: the Q&A pass rate, the SPA review's catch list, the diligence recall and the disclosure gaps found, the handbook recall. Then show governance in one slide: policy, tiers, client guidelines. And end on a decision: approve a pilot in two practice groups, with named champions and a date to decide whether to scale.

When you can give that demo comfortably, you're ready to have this conversation with a real firm.

===GUIDE
### The handbook workflow

| Step | Output |
|---|---|
| Run the skill against the checklist and state reference | `work-product/brightwater-issues.md` |
| Check every state in the footprint separately | Franklin, Columbia, Lincoln, Madison |
| Draft the client cover memo | `work-product/brightwater-cover-memo.md` |
| Measure | Recall and precision against `answer-keys/brightwater-handbook-key.md` |

### The trap
Lincoln requires 24 hours of paid sick leave for full-time employees only. Brightwater gives full-time employees 40 hours. That's compliant; flagging it is a false positive.

### Demo structure

| Minute | Show | Evidence beside it |
|---|---|---|
| 1 | The problem in partners' words | Time spent today on diligence, policy questions, handbook audits |
| 2 to 3 | Firm Q&A answering three questions | Test pass rate from Sprint 2 |
| 4 to 5 | SPA review and the partner email | Findings caught versus the playbook |
| 6 to 7 | Diligence tracker and schedule gaps | Recall, precision and revenue at risk |
| 8 | Handbook issues table | Recall and the trap it avoided |
| 9 | Governance | Policy v1.0, risk tiers, OCG checklist |
| 10 | The ask | Pilot in two groups, champions, decision date |

===QUIZ
? Why is the multistate handbook audit a good L&E pilot?
+ It's checklist-driven, repeats across states and clients, and associates find it tedious
- It requires no lawyer review
- Every handbook is identical
- It involves no client data
= Repetitive, structured work with clear outputs suits a skill and a test set.

? Brightwater gives full-time employees 40 hours of sick leave; Lincoln requires 24 for full-time employees. What should the review say about Lincoln?
- Flag it as High risk
+ Nothing: it's compliant, and flagging it would be a false positive
- Flag it for partner review
- Recommend reducing the hours
= Precision protects the client's money and the partner's credibility.

? What should every workflow in the demo show beside it?
- The vendor's logo
+ Its measured results from your test sets
- The model's parameter count
- A long technical explanation
= Evidence beside each feature turns a demo into a decision.

? How should the demo end?
- With the most impressive feature
+ With a specific decision: a pilot in two practice groups, named champions and a decision date
- With a price list
- With questions only
= A clear ask moves the firm forward.

? Which item belongs in the governance minute?
+ Policy v1.0, the use-case risk tiers and how client OCGs are honored
- The code of the skills
- Every chat transcript
- The model's training data
= Partners need to see the work is safe as well as useful.

===LAB
### 1. Run the handbook review {12 min}
In Claude Code in `hp-workspace` (with no deny rule on `employment/`):

```prompt Review the handbook
/hp-handbook-review Review employment/matters/2026-0533-brightwater-handbook/brightwater-employee-handbook-2025.md for Brightwater Retail Group, which has employees in Franklin, Columbia, Lincoln and Madison. Use employment/reference/handbook-review-checklist.md and employment/reference/fictional-state-requirements.md. Write the issues table to work-product/brightwater-issues.md and a 150-word client cover memo to work-product/brightwater-cover-memo.md.
```

### 2. Measure it {8 min}
Compare `work-product/brightwater-issues.md` with `answer-keys/brightwater-handbook-key.md` in your original lab files. The key has 12 issues.

- Recall = key issues found ÷ 12
- Precision = key issues found ÷ total issues flagged
- Did it flag Lincoln sick leave? (It shouldn't.)

:::notes Recall, precision, and the miss or false alarm you'd fix first

### 3. Fix and re-run once {7 min}
Edit `~/.claude/skills/hp-handbook-review/SKILL.md` to fix the biggest miss or false alarm. Typical fixes: add a step that checks for missing policies (the lactation policy is absent, not wrong); add a rule to confirm compliance before flagging a state item. Re-run and re-measure.

:::notes Before and after numbers

### 4. Build your scoreboard {6 min}
Collect your numbers from the sprint into one table: Q&A pass rate (Sprint 2), SPA review findings caught and missed (Sprint 3), diligence recall and precision (Sprint 4), handbook recall and precision (Sprint 5).

:::notes Your scoreboard

### 5. Script the demo {12 min}
```prompt Demo script
Write a ten-minute demo script for Harrow & Pike's managing partner, following this structure: minute 1, the problem in partners' words; minutes 2 to 3, firm Q&A; 4 to 5, SPA review; 6 to 7, diligence; 8, handbook review; 9, governance; 10, the decision I'm asking for. For each segment give what I show on screen, what I say in two or three sentences, and the evidence I cite from this scoreboard: [paste your scoreboard]. The ask: approve a 10-week pilot in the Corporate and L&E groups with two associate champions each, a partner sponsor, test sets run weekly, and a scale-or-stop decision at week 10. Plain, confident language for a skeptical audience.
```

Rehearse it once out loud, with a timer.

:::notes Your final ask, in one sentence, and the question you expect the managing partner to ask first

### You've finished the course
You've built a prompt library entry, a practice Project, three skills, a diligence agent, a connector plan, a data readiness assessment, a governance package, test sets with measured results and a blueprint. That's the toolkit for helping a firm build its AI environment. The next step is a real conversation with a real firm, using everything here except the documents.
