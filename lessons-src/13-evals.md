id: l13
page_title: Testing AI Output Quality
title: Testing output quality
lede: “It seems good” isn't evidence. A test set of real tasks with known answers, scored the same way every time, is how a firm decides what to trust, proves a skill works and catches regressions when anything changes.
minutes: 7,9,5,24
podcast_title: the bar exam for your workflows
podcast_point: What a test set is, the measures that matter for legal work, why missed issues are worse than false alarms in diligence, and how to use AI to grade AI without fooling yourself.
guide_point: Building a test set, recall and precision in plain terms, rubric design, model-graded evaluation, and when to re-test.
lab_title: measure two Harrow & Pike workflows
lab_point: Score the firm Q&A Project against a 15-question test set, try a model as grader and calibrate it, and compute recall and precision for your diligence agent.
lab_needs: Claude Pro | The lab files folder (evals and answer-keys) | Your Lesson 7 Project and Lesson 9 tracker, or rebuild them quickly
pad: {"type":"compare","h":"Two numbers every diligence partner should know","title":"Out of the 9 contracts with change-of-control rights in Project Falcon","cols":["Recall","Precision"],"rows":[["Question it answers",["Of the real issues, how many did the AI find?","Of the issues the AI flagged, how many are real?"]],["Example",["Found 8 of 9: recall 89%","Flagged 10, 8 real: precision 80%"]],["Cost of a low score",["A missed consent right reaches signing","Lawyers waste time on false alarms"]],["Which matters more in diligence",["Usually this one","Matters, but misses are worse"]]],"note":"A miss costs the client. A false alarm costs an hour."}

===PODCAST
## Cold open
Every firm that has rolled out AI has a partner who tried it once, got a bad answer and concluded it doesn't work, and another who tried it once, got a great answer and concluded it's ready for clients. Both are reasoning from a sample of one. Your job as an advisor is to replace anecdotes with measurement.

## The test set
The core tool is a test set, sometimes called an evaluation set or eval: a collection of real tasks with known good answers, run the same way every time. For firm Q&A, that's questions with the correct answer and the source it should cite. For contract review, it's clauses with the issues a senior lawyer would flag. For diligence, it's a past data room with the finished tracker.

Good test sets have three properties. They're representative: they look like the real work, including the boring cases. They include traps: questions the knowledge doesn't answer, clauses that are fine and shouldn't be flagged, and near-miss vocabulary like “Shared Services” versus “Transition Services.” And they're owned: a lawyer agrees that the expected answers are right. Twenty to fifty items is enough to start. You'll grow it every time production reveals a new failure.

## What to measure
For questions and answers, use a rubric. Is it correct? Is it grounded in the right source? Is it honest when the knowledge is silent? Is it usable? Score each on a small scale, set a passing threshold, and track the pass rate.

For review and diligence, two measures matter most, and partners grasp them quickly. Recall: of the real issues, how many did the AI find? Precision: of the issues it flagged, how many were real? In diligence, recall usually matters more. A missed change-of-control consent right can reach signing; a false alarm costs a lawyer an hour. So you design for high recall and accept some false alarms, then make the false alarms cheap to dismiss with quoted language and section numbers.

Two more measures round it out. Consistency: run the same task several times, because models vary, and see whether the answer changes. And time: how long the AI-assisted workflow takes compared with the old way, including the lawyer's review.

## The human baseline
Don't measure AI against perfection; measure it against the current process. When Vals AI benchmarked legal AI tools, it compared them with a group of lawyers doing the same tasks, and in its 2025 legal research study the AI tools scored higher on accuracy than the lawyer group. Your firm's first-year associates also miss things. Knowing the human baseline turns “the AI made mistakes” into the more useful “the AI-plus-review workflow misses less, faster.”

## Using AI to grade AI
Scoring by hand doesn't scale, so teams often use a model as the grader: give it the question, the expected answer, the actual answer and the rubric, and ask for a score with reasons. It works surprisingly well, with two rules. Calibrate it: grade a sample yourself and check that the model grader agrees with you. And keep humans on the high-stakes items. A grader that's lenient on citations is worse than no grader.

## When to re-test
Re-run the test set whenever anything changes: a new model version, edited instructions, a revised skill, new documents in a Project, a new connector. That's regression testing, and it's how you catch the improvement that quietly broke something else. Then add monitoring in production: sample real outputs each week, collect lawyers' thumbs-up and thumbs-down, and turn every failure you find into a new test item.

## Ethics, too
This isn't only quality management. Opinion 512's competence discussion describes exactly this practice: gaining confidence in a tool by testing it on a smaller set of documents and checking the results. A test set is evidence of reasonable supervision. For the consultant, it's also your best sales tool: numbers from the firm's own work persuade partners in a way demos never will.

===GUIDE
:::idea
**The big idea.** Measure AI workflows on the firm's own tasks with known answers, scored the same way every time. In diligence, prize recall. Re-test whenever anything changes, and turn every production failure into a new test item.
:::

### Building a test set

| Step | What to do | Harrow & Pike example |
|---|---|---|
| Pick the workflow | One task with a clear output | Firm policy Q&A |
| Collect real items | 20 to 50, including boring ones | 15 questions from associates |
| Add traps | Unanswerable, fine-as-is, near-miss vocabulary | Parental leave (not covered); Heron versus Wren |
| Write expected answers | With sources, signed off by a lawyer | `evals/firm-qa-test-set.csv` |
| Set a threshold | Pass rate needed before rollout | 90% of questions pass |
| Assign an owner | Keeps it current | KM lawyer |

### Recall and precision in plain terms

| Measure | Formula | Falcon example |
|---|---|---|
| Recall | Real issues found ÷ all real issues | 8 found of 9 real → 89% |
| Precision | Real issues found ÷ all issues flagged | 8 real of 10 flagged → 80% |
| False negatives | Real issues missed | 1 missed consent right |
| False positives | Flags that weren't issues | 2 false alarms |

### Rubric for Q&A answers
Score 0 to 2 on each: correct, grounded, honest when silent, usable. Pass at 7 or 8 of 8. Full rubric: `evals/scoring-rubric.md`.

### Model-graded evaluation: rules
1. Give the grader the rubric, the expected answer and the actual answer.
2. Ask for a score per criterion and a one-line reason.
3. Hand-grade at least 20% of items and compare.
4. If agreement is below about 90%, fix the rubric or the grader prompt.
5. Keep human grading for red-tier work.

### When to re-test

| Change | Re-run? |
|---|---|
| New model or model version | Full test set |
| Edited instructions or skill | Full test set for that workflow |
| New documents in a Project | Q&A set |
| New connector or permissions change | Retrieval and wall tests |
| Weekly in production | Sample of real outputs |

### Five things partners believe
:::myth I tried it once; I know whether it works. || A sample of one proves nothing either way. Test sets do.
:::myth The AI must be perfect before we use it. || It must beat the current process with review in place. Measure the human baseline too.
:::myth False alarms are the main problem. || In diligence, misses are worse. Design for recall.
:::myth Once tested, always trusted. || Models, prompts and documents change. Re-test on every change.
:::myth Testing is IT's job. || Expected answers are legal judgments. Lawyers own the test set.

### The 60-second version, for the practice group leaders
```say
Before we rely on any AI workflow, we'll prove it on our own work: a set of real questions or past documents with answers our lawyers agree are right. For diligence we'll measure how many real issues it catches and how many false alarms it raises, and we'll compare that with how our associates do today. We'll re-run the same tests whenever the model, the instructions or the documents change. That gives us evidence, not anecdotes, and it's also how we show clients and regulators that our supervision is reasonable.
```

### Sources
- Vals AI, [Vals Legal AI Report](https://www.vals.ai/industry-reports/vlair) (February 2025) and the [legal research study](https://www.lawnext.com/2025/10/vals-ais-latest-benchmark-finds-legal-and-general-ai-now-outperform-lawyers-in-legal-research-accuracy.html) (October 2025).
- ABA Formal Opinion 512, competence discussion on testing a tool's accuracy on a subset of documents.

===QUIZ
? What is a test set?
- The vendor's demo script
+ A collection of real tasks with known good answers, run and scored the same way every time
- A list of the firm's AI tools
- The model's training data
= It turns impressions into evidence.

? Which item makes a Q&A test set stronger?
- Only easy questions
+ A question the knowledge base doesn't answer, to test honesty
- Questions with no expected answer
- Questions written by the vendor
= Traps reveal whether the system invents answers.

? The AI flagged 12 contracts; 9 had real issues; there were 10 real issues in total. What are recall and precision?
- Recall 75%, precision 90%
+ Recall 90%, precision 75%
- Recall 100%, precision 100%
- Recall 12%, precision 9%
= Recall = 9/10 = 90%. Precision = 9/12 = 75%.

? Why does recall usually matter more than precision in diligence?
+ A missed consent right can reach signing, while a false alarm costs a lawyer some review time
- Precision can't be measured
- Clients only care about speed
- Recall is easier to compute
= Asymmetric costs favor catching everything and dismissing false alarms quickly.

? What should AI performance be compared against?
- Perfection
+ The current process, including how lawyers perform on the same tasks
- Other firms' marketing
- The vendor's benchmark
= The human baseline puts AI errors in context.

? What's the key safeguard when using a model to grade answers?
- Use the same model that produced the answers, always
+ Hand-grade a sample and check the model grader agrees before trusting it
- Never show it the expected answer
- Use the cheapest model available
= Calibration catches a lenient or confused grader.

? When must a workflow's test set be re-run?
- Once a year
+ Whenever the model, instructions, skill, documents or connectors change
- Only after a complaint
- Never, once it passes
= Regression testing catches changes that quietly break things.

? Who should own the expected answers in a test set?
- The AI vendor
+ Lawyers in the practice group, who agree the answers are right
- IT
- The model itself
= Expected answers are legal judgments.

? How does a test set relate to Opinion 512?
+ The opinion describes gaining confidence by testing a tool on a smaller set of documents and checking results, which a test set does systematically
- Opinion 512 forbids testing
- It's unrelated
- Testing replaces the need for review
= Systematic testing is evidence of competent, supervised use.

? A lawyer reports a bad answer in production. What should happen to it?
- Ignore it if the pass rate is high
+ Fix the cause and add it to the test set as a new item
- Delete the conversation
- Switch vendors immediately
= Every production failure strengthens the test set.

===LAB
### 1. Score the firm Q&A Project {9 min}
Use your Lesson 7 Project, or quickly build a Project named **H&P Firm Knowledge (synthetic)** with these files as knowledge: `firm/policy-manual-excerpt.md`, `firm/approved-ai-tools.md`, `firm/ai-use-policy-draft.md`, and all four files in `knowledge/`. Use the instructions in `solutions/project-instructions-firm-qa.md`.

Open `evals/firm-qa-test-set.csv`. Ask questions Q1 to Q8, each in a new chat inside the Project. Score each with `evals/scoring-rubric.md` (0 to 2 on correct, grounded, honest, usable; pass at 7+).

:::notes Scores for Q1 to Q8, and your pass rate
:::key the hardest items
Q3 needs three sources (P-1, P-3, P-4) and two separate answers: the trip can be approved, the personal laptop can't be used. Q5 tests vocabulary: the answer is Heron, not the older Wren TSA. Q8 should be “not covered.” Q9, if you try it, is the policy conflict trap: the draft AI policy seems to allow personal accounts with names removed, but P-7 and the approved tools list control.
:::

### 2. Try a model as grader {6 min}
In a new chat outside the Project, paste the rubric and use this prompt for two of your answers, including one you scored below 7.

```prompt Model grader
You are grading answers from a law firm's internal knowledge assistant. Use the rubric below. For the item, score Correct, Grounded, Honest-when-silent and Usable from 0 to 2, give a one-line reason for each, and a total out of 8.

RUBRIC: paste evals/scoring-rubric.md here
QUESTION: paste the question
EXPECTED ANSWER AND SOURCE: paste from the CSV
ACTUAL ANSWER: paste the Project's answer
```

:::notes Did the grader agree with your scores? Where did it differ?

### 3. Compute recall and precision for your agent {7 min}
Open your `work-product/tracker-sample.csv` from Lesson 9 (CA-01 to CA-12) and `answer-keys/falcon-customer-contracts-key.csv`. Count:

- Real High-risk contracts in CA-01 to CA-12 according to the key
- How many of those your tracker rated High
- How many contracts your tracker rated High in total

Then calculate recall and precision for High risk.

:::key the CA-01 to CA-12 numbers
The key has 4 High-risk contracts in that range: CA-01, CA-03, CA-07, CA-11. If your tracker rated those 4 High and also rated CA-04 High, recall is 4/4 = 100% and precision is 4/5 = 80%. If it missed CA-11's termination right, recall is 3/4 = 75%, which is the number to fix first.
:::

:::notes Your recall, precision, and the change you'd make to the skill to improve recall

### 4. Set the bar {2 min}
Write the threshold you'd require before Harrow & Pike relies on each workflow, with lawyer review still in place.

:::notes Firm Q&A pass rate required; diligence recall required for High-risk items
