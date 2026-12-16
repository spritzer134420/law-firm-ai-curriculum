id: l8
page_title: Skills for Law Firms
title: Skills: packaging firm know-how
lede: A skill is a folder of instructions, examples and reference files that Claude loads on its own when a task matches. It's how a tested prompt and a playbook become a reusable firm workflow.
minutes: 6,8,5,26
podcast_title: from prompt to playbook skill
podcast_point: What a skill is, how Claude decides to load one, why the description line matters most, and how a firm governs a skill library.
guide_point: Skill anatomy, writing descriptions that trigger reliably, where skills run, and how to manage a firm skill library.
lab_title: build Harrow & Pike's indemnity-review skill
lab_point: Turn Lesson 2's prompt and the buyer playbook into a skill, upload it to Claude, and test that it triggers and performs on two clauses.
lab_needs: Claude Pro on claude.ai, with code execution enabled | The lab files folder | A text editor (Notepad, TextEdit in plain-text mode, or VS Code)
pad: {"type":"flow","h":"From prompt to skill","title":"How a tested prompt becomes a firm workflow","items":[["Tested prompt","The Lesson 2 prompt that works on more than one clause"],["SKILL.md","Name, description, steps, format, rules, one example"],["Reference files","The playbook, loaded only when needed"],["Package","Zip the folder; the folder is the zip's root"],["Test triggers","Does it load when it should, and only then?"],["Govern","Owner, version, test set, change log"]],"hot":[1],"note":"The description decides when the skill fires. Write it like a docket entry."}

===PODCAST
## Cold open
In Lesson 2 you built a prompt that reviews indemnification clauses against Harrow & Pike's playbook. It works. Now picture two hundred associates using it. Half paste an old version. A quarter forget the playbook. Someone improves it and the improvement lives in their own notes. That's the problem skills solve.

## What a skill is
A skill is a folder. Inside is a file called SKILL.md: a short header with a name and a description, then plain instructions, the steps, the output format, the rules and an example. The folder can also hold reference files, such as the playbook, and even scripts that Claude can run.

The clever part is how it loads. Claude always sees the name and description of every enabled skill, which costs almost nothing. When a request matches a description, Claude reads the full instructions. Only if the instructions point to a reference file and the task needs it does Claude open that file. Anthropic's documentation calls this progressive disclosure, and it means a firm can have dozens of skills enabled without cluttering every conversation.

## Why the description matters most
Because Claude decides whether to use a skill from its description, the description is the most important sentence you'll write. Too vague, and the skill never fires. Too broad, and it fires on the wrong task. A good description says what the skill does and when to use it, with the words a lawyer would actually type: “Reviews indemnification and limitations provisions in a stock or asset purchase agreement against Harrow & Pike's buyer-side playbook. Use when asked to review, mark up or compare an indemnity, basket, cap, survival, sandbagging or fraud provision for a buyer.” Think of it as a docket entry: specific enough that the right matter finds it.

## Where skills run
Skills work across Anthropic's products. In the Claude app, you upload a zipped skill folder under Customize, then Skills, and Claude uses it in any chat; this needs code execution turned on. In Claude Code, skills live in a folder on your computer, either personal ones for all your work or project ones inside a matter folder, and you can call them by name with a slash. Developers can also upload skills through the API. And in 2026 Anthropic published legal plugins that bundle skills for contract review and NDA triage, which is a useful model to study before writing your own.

## Skills versus Projects versus prompts
A quick way to keep them straight. A prompt is a one-time assignment. A Project is a place: standing instructions and a shelf of documents for a group of chats. A skill is a procedure: a repeatable way of doing a specific task, which travels with the user into any chat or any matter folder. In practice they combine. The L&E Project from Lesson 7 can hold the references while a handbook-review skill supplies the procedure.

## Governing a skill library
Once skills exist, they need the same care as precedents. Each one needs an owner, a version number, a test set that proves it works, and a change log. On Team and Enterprise plans, administrators can provision skills for the whole organization, which is how a firm makes sure everyone uses the approved version. And skills that include scripts deserve a security review, because a script is code that runs.

## For the consultant
Skills are where your earlier work compounds. The prompt library from Lesson 2 becomes the first batch of skills. The playbooks the practice groups already maintain become reference files. And the test sets you'll build in Lesson 13 prove each skill works before rollout. Today you'll build the first one.

===GUIDE
:::idea
**The big idea.** A skill packages a procedure, its rules, its format and its reference material into a folder Claude loads only when the task matches. The description decides when it fires; the test set proves it works.
:::

### Anatomy of a skill folder

| Part | Required? | What it holds | Example |
|---|---|---|---|
| Folder name | Yes | Must match the skill's name | `hp-indemnity-review/` |
| SKILL.md header | Yes | `name` and `description` between `---` lines | name: hp-indemnity-review |
| SKILL.md body | Yes | Steps, output format, rules, one example | Six-column table; quote exactly |
| Reference files | No | Long material read only when needed | `reference/playbook.md` |
| Scripts | No | Code Claude can run for deterministic steps | A script that builds a CSV tracker |

### How a skill loads

| Stage | What Claude reads | Cost |
|---|---|---|
| Always | Name and description of every enabled skill | Tiny |
| When a request matches | The full SKILL.md body | Moderate |
| When the steps need it | Reference files and scripts | Only when used |

### Writing descriptions that trigger reliably
- Start with what it does, then “Use when…” with the words users type.
- Name the document types (SPA, APA, handbook) and the clause names (basket, cap, survival).
- Say who it's for (buyer side), so it doesn't fire for seller-side work.
- Avoid generic phrases like “helps with contracts.”
- Test with five prompts that should trigger it and two that shouldn't.

### Where skills run

| Surface | How to add a skill | Notes |
|---|---|---|
| Claude app (web, desktop) | Upload a zip under Customize > Skills | Requires code execution enabled |
| Claude Code | `~/.claude/skills/<name>/SKILL.md` (personal) or `.claude/skills/<name>/SKILL.md` in a project folder | Call by name with `/name` |
| Claude API | Upload through the Skills API | For firm-built applications |
| Team and Enterprise | Administrators provision skills to the organization | How firms enforce approved versions |

### Prompt, Project or skill?

| Use a… | When | Example |
|---|---|---|
| Prompt | One-off task | “Summarize this deposition for the partner.” |
| Project | A group of chats needs the same instructions and references | L&E practice assistant |
| Skill | A repeatable procedure should travel into any chat or matter | Buyer-side indemnity review |

### Five things partners believe
:::myth A skill is just a long prompt. || It's a package: procedure, format, rules, examples and reference files, loaded only when relevant.
:::myth More skills slow Claude down. || Only names and descriptions load until a skill is needed.
:::myth If it works for me, it's ready for the firm. || It needs an owner, a version, a test set and admin provisioning.
:::myth Skills replace the playbook. || The playbook becomes the skill's reference file. The practice group still owns it.
:::myth Scripts in skills are harmless. || Scripts are code. Review them like any software.

### The 60-second version, for the knowledge management director
```say
Skills are how our playbooks become workflows. Each skill is a folder with step-by-step instructions, the required output format and the playbook as a reference file, and Claude loads it automatically when a lawyer asks for that task. We manage them like precedents: an owner in the practice group, version numbers, a test set that proves each one works, and central provisioning so everyone uses the approved version.
```

### Sources
- Anthropic, [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) and [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/).
- Claude Code docs, [Skills](https://code.claude.com/docs/en/skills).
- Anthropic, [Legal plugin](https://claude.com/marketplace/plugins/legal) and the open-source [claude-for-legal repository](https://github.com/anthropic-experimental/claude-for-legal).

===QUIZ
? What is the minimum a skill needs?
- A script and a model
+ A folder containing SKILL.md with a name and description in its header
- A Team plan
- A playbook file
= Everything except SKILL.md is optional. The folder name must match the skill's name.

? How does Claude decide to use a skill?
- It uses every skill on every request
+ It matches the request against each enabled skill's description, then reads the full instructions
- The user must always type its name
- It asks the administrator
= Descriptions are always visible; the body loads when the request matches.

? Why put the playbook in a reference file rather than in SKILL.md?
+ Long material is read only when the steps need it, keeping everyday use lightweight
- SKILL.md can't contain tables
- Reference files are encrypted
- The playbook must be hidden from Claude
= Progressive disclosure keeps context lean and lets the practice group maintain the playbook separately.

? Which description is most likely to trigger at the right times?
- “Helps lawyers with contracts.”
- “Indemnity.”
+ “Reviews indemnification and limitations provisions in an SPA or APA against Harrow & Pike's buyer-side playbook. Use when asked to review a basket, cap, survival, sandbagging or fraud provision for a buyer.”
- “The best legal skill.”
= Specific actions, document types, clause names and side make triggering reliable.

? Where do personal skills live in Claude Code?
- In the browser's downloads folder
+ `~/.claude/skills/<skill-name>/SKILL.md`
- Inside every chat
- On Anthropic's servers only
= Project skills live in `.claude/skills/` inside a project folder.

? You zip a skill and the upload fails. What's the most likely packaging mistake?
- The zip is too small
+ SKILL.md sits at the zip's root instead of inside the skill folder
- The folder has a reference file
- The description is too specific
= The zip should contain the skill folder as its root, with SKILL.md inside it.

? How does a skill differ from a Project?
+ A skill is a repeatable procedure that travels into any chat or matter; a Project is a workspace with standing instructions and documents
- They're identical
- Projects can't use skills
- Skills can't contain reference files
= They combine well: the Project holds references; the skill supplies the procedure.

? What makes a skill ready for firm-wide use?
- It worked once
+ An owner, a version, a passing test set, a change log and administrator provisioning
- A long description
- Being shared in email
= Firm skills are governed like precedents.

? Why do skills with scripts need a security review?
- Scripts slow Claude down
+ Scripts are code that runs, so they need the review any software gets
- Scripts can't run in Claude
- Bar rules forbid scripts
= Treat executable content with the same care as other software.

? What did Anthropic publish in 2026 that's useful to study before writing firm skills?
- A model trained on case law
+ Open-source legal plugins that bundle skills for contract review and NDA triage
- A law school curriculum
- A billing system
= The legal plugins show how playbook-driven review can be packaged.

===LAB
### Before you start
You need the lab files on your computer, and code execution turned on in Claude's settings (skills require it). A reference solution is in `lab-files/harrow-pike/solutions/skills/hp-indemnity-review/` if you get stuck. Try first without looking.

### 1. Make the folder {4 min}
1. Create a folder named exactly `hp-indemnity-review`.
2. Inside it, create a folder named `reference`.
3. Copy `lab-files/harrow-pike/corporate/playbooks/spa-buyer-playbook.md` into `reference` and rename the copy `playbook.md`.

### 2. Write SKILL.md {10 min}
Create a plain-text file named `SKILL.md` inside `hp-indemnity-review`. Start from this skeleton and fill in the parts in capitals, using what you learned in Lesson 2.

```code SKILL.md skeleton
---
name: hp-indemnity-review
description: WRITE ONE OR TWO SENTENCES: WHAT IT DOES, THEN "Use when..." WITH THE WORDS A LAWYER WOULD TYPE.
---

# Harrow & Pike buyer-side indemnity review

## When to use
WHO IS THE CLIENT, WHAT DOCUMENT, WHAT TASK.

## Steps
1. Read reference/playbook.md for items 1 to 8 (basket through exclusive remedy).
2. QUOTE FIRST: EXTRACT THE CLAUSE LANGUAGE FOR EACH ITEM, INCLUDING ANY DEFINITION THAT MATTERS.
3. CLASSIFY EACH ITEM: Meets opening position / Within fallback (needs partner approval) / Beyond walk-away / Not addressed.
4. DRAFT A REDLINE FOR EACH ITEM NOT AT THE OPENING POSITION.
5. SUMMARIZE FOR THE DEAL PARTNER IN THREE SENTENCES.

## Output format
DESCRIBE THE TABLE COLUMNS.

## Rules
- WRITE AT LEAST FOUR RULES (QUOTING, SILENCE, NO MARKET TALK, DON'T INVENT ISSUES).

## Example row
WRITE ONE FINISHED ROW SHOWING THE FORM.
```

:::notes Your description line, exactly as written

### 3. Package and upload {4 min}
1. Zip the `hp-indemnity-review` folder itself. On a Mac: right-click the folder, then Compress. On Windows: right-click, Send to, Compressed (zipped) folder. The zip must contain the folder, with SKILL.md inside it.
2. In Claude, open Customize, then Skills, and upload the zip. Make sure the skill is turned on.

### 4. Test that it triggers {4 min}
In new chats (outside any Project), send each prompt and check whether Claude used the skill. You'll usually see it mentioned in Claude's thinking or response.

```prompt Should trigger
We represent the buyer. Mark up this limitations clause against our playbook:

9.4 (a) Sellers shall not be liable until Losses exceed one percent (1%) of the Purchase Price, and then only for the excess. (b) The aggregate liability of Sellers shall not exceed ten percent (10%) of the Purchase Price, except for Intentional Fraud. (c) Representations survive for twelve (12) months. (d) Sellers shall not be liable for any breach of which Buyer had knowledge before Closing.
```

```prompt Should not trigger
Draft a two-paragraph client alert about a new state law requiring paid sick leave for part-time employees.
```

:::notes Did each prompt behave as expected? If not, how did you change the description?

### 5. Test quality on two clauses {4 min}
Run the skill on the Falcon clause and on Case B from `lab-files/harrow-pike/evals/indemnity-review-test-set.md`. Compare with the expected findings in that file.

:::key what a passing skill does
On the Falcon clause it finds all eight items, including “Not addressed” for the materiality scrape and the narrow Intentional Fraud definition. On Case B it finds three gaps (sandbagging not addressed, Fraud placed under the Purchase Price cap, and no fraud carve-out from survival) and presents any questions about undefined terms as clarifications, not departures. If it adds market commentary, strengthen the rule. If it misses the fraud definition, add a step telling it to find and quote defined terms. Then bump the version: you just maintained a firm asset.
:::

:::notes Findings on each clause, and the change you'd make for v1.1
