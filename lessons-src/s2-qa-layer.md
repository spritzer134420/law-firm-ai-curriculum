id: s2
page_title: Sprint 2 Firm QA Layer
kicker: Build sprint, session 2 of 5
labels: Briefing,Reference,Check,Build
title: The firm-wide Q&A layer
lede: Build the assistant every lawyer at Harrow & Pike would use first: answers about firm policies, IT, practice FAQs and precedents, with citations, honest silence, and a test score you can show the AI Committee.
minutes: 4,6,4,45
podcast_title: the first thing everyone uses
podcast_point: Why firm Q&A is the right first deployment, and what “done” means for it.
guide_point: The architecture of the Q&A layer, the source-priority rule, and the deployment note format.
lab_title: build, test and tune to the threshold
lab_point: Build the Project, run all 15 test questions, tune instructions until it passes the threshold, and write the deployment note.
lab_needs: Claude Pro on claude.ai | The workspace from Sprint 1 (or the lab files) | The scoring rubric in evals/
pad: {"type":"flow","h":"The Q&A layer","title":"From associate question to cited answer","items":[["Question","“Can I bill time learning the AI tool?”"],["Project instructions","Sources, priority, citation and silence rules"],["Knowledge","Policies, IT FAQ, guides, precedent index"],["Answer","Cited, short, honest when silent"],["Test set","15 questions scored weekly"]],"hot":[1],"note":"Done means it passes the test set, not that the demo went well."}

===PODCAST
## Briefing
Ask associates at any firm what they'd use an AI assistant for first, and you'll hear the same things. Can I bill this? Who do I ask for staffing? What's the travel rule? Where's the form for this kind of deal? The answers exist, spread across policy manuals, guides, FAQs and precedent indexes. The questions land on senior associates, office administrators and knowledge management, over and over.

That makes firm Q&A the right first deployment. It's green-tier work under the risk model from Lesson 12: internal, low stakes, high volume. It's easy to explain. And it trains every lawyer in how the tools behave, including the habit of checking citations.

Today you'll build it as a Project over the firm knowledge, and then do the part most firms skip: test it against fifteen questions with known answers and tune it until it passes. The test set includes traps: a question the knowledge doesn't answer, a vocabulary mismatch between “IT transition” and “Shared Services Agreement,” and a conflict between the draft AI policy, which seems to allow personal accounts, and the actual policy, which forbids them. That last trap is why the instructions need a source-priority rule: approved policy beats a draft.

By the end you'll have something you could take to an AI Committee: instructions, a knowledge list, a test score and a short deployment note with an owner and a review date.

===GUIDE
### Architecture

| Layer | Contents |
|---|---|
| Instructions | Role, source priority, citation rule, silence rule, matter-advice boundary, length |
| Knowledge | Policy manual, approved AI tools, draft AI policy (as a draft), new associate guide, IT FAQ, KM precedent index, L&E FAQ |
| Test set | `evals/firm-qa-test-set.csv`, 15 questions |
| Rubric | `evals/scoring-rubric.md`, pass at 7 of 8 |
| Threshold | At least 13 of 15 questions pass |

### Source priority
1. Policy manual and approved tools list (approved policy)
2. Guides and FAQs (explanatory)
3. Precedent index (reference)
4. Drafts, which are never authoritative; say a draft is a draft

### Deployment note format
- **Name and version**
- **Owner and backup**
- **Users and scope** (what it's for, what it's not for)
- **Knowledge list** with dates
- **Test results** (pass rate, failures and fixes)
- **Known limits**
- **Review date**

===QUIZ
? Why is firm Q&A a good first deployment?
+ It's internal, lower-risk, high-volume work that teaches every lawyer how the tools behave
- It needs no instructions
- It replaces the conflicts system
- It requires agents
= Green-tier, visible value and broad training benefit.

? The draft AI policy seems to allow personal accounts; Policy P-7 forbids them. What should the assistant do?
- Average the two
+ Follow the approved policy, P-7, and note that the other document is a draft
- Refuse to answer
- Follow the more recent document
= A source-priority rule resolves conflicts in favor of approved policy.

? What counts as “done” for the Q&A layer?
- A successful demo
+ Passing the agreed threshold on the test set, with an owner and review date recorded
- Uploading all the files
- Ten lawyers liking it
= Done is defined by evidence and ownership.

? Which question tests vocabulary mismatch?
+ Asking for the best form for a long IT transition, where the answer is the Heron Shared Services Agreement
- Asking about gift limits
- Asking about USB drives
- Asking about CLE hours
= The best document uses different words than the question.

? What goes in the deployment note's known limits?
- Nothing; limits discourage use
+ What the assistant doesn't cover and where it failed in testing, so users know when to ask a person
- The vendor's roadmap
- Every chat transcript
= Honest limits build trust and guide escalation.

===LAB
### 1. Build the Project {8 min}
1. Create a Project named **H&P Firm Knowledge v1 (synthetic)**.
2. Add knowledge: `firm/policy-manual-excerpt.md`, `firm/approved-ai-tools.md`, `firm/ai-use-policy-draft.md`, and all four files in `knowledge/`.
3. Paste the instructions from `solutions/project-instructions-firm-qa.md`, then add one line of your own about source priority, using the reference above.

:::notes The source-priority line you added

### 2. Run the full test set {20 min}
Open `evals/firm-qa-test-set.csv`. Ask all 15 questions, each in a new chat inside the Project. Score each with the rubric. Keep a tally: question, score out of 8, pass or fail, what went wrong.

:::key where systems usually fail
Q3 (three sources and two answers), Q5 (Heron versus Wren), Q8 and Q15 (should be “not covered”), and Q9 (the draft-policy trap). If Q9 fails, your source-priority rule isn't explicit enough: name the documents. If Q8 or Q15 fail, strengthen the silence rule and tell it not to use general knowledge.
:::

:::notes Your first-run pass rate and the failed question numbers

### 3. Tune and re-test {12 min}
Change the instructions to fix the failures. Re-run only the failed questions, then two that passed, to check you didn't break anything. Repeat until at least 13 of 15 pass.

:::notes Each instruction change and its effect

### 4. Write the deployment note {5 min}
```prompt Draft the deployment note
Draft a one-page deployment note for the AI Committee about "H&P Firm Knowledge v1" using this information: [paste your knowledge list, final instructions, test results and failures]. Use these headings: Name and version; Owner and backup; Users and scope; Knowledge list with dates; Test results; Known limits; Review date. Plain language.
```

:::notes Your final pass rate, and the owner you'd propose at a real firm
