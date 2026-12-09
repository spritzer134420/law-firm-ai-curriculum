id: l7
page_title: Projects and Knowledge Bases
title: Projects and knowledge bases
lede: A Project is the simplest piece of firm AI infrastructure: standing instructions, curated documents and a place to work. Built well, it is a practice group's first knowledge assistant.
minutes: 6,8,5,26
podcast_title: the practice group binder
podcast_point: What a Project is, what belongs in its knowledge and instructions, and where Projects stop and connectors begin.
guide_point: Design rules for instructions and knowledge, a curation checklist, and the governance a firm Project needs.
lab_title: build the L&E practice assistant
lab_point: Build a Project for Harrow & Pike's L&E group from the lab files, test it against tricky questions, and tune its instructions until it answers honestly.
lab_needs: Claude Pro on claude.ai | The lab files folder from the course repository (employment and knowledge folders) | About 26 minutes
pad: {"type":"stack","h":"A Project, layer by layer","title":"What a practice group binder becomes when Claude can read it","items":[["Instructions","Standing orders read before every chat: role, sources, citation rules, what to do when silent"],["Knowledge","Curated, current, authoritative documents: checklists, FAQs, references"],["Chats","Where the work happens; each starts with the instructions and knowledge"],["Owner and review date","A named lawyer keeps it current; stale knowledge is the main failure"]],"hot":[0],"note":"A binder nobody updates is worse than no binder."}

===PODCAST
## Cold open
Every practice group has a binder, even if it's digital now: the checklist for handbook reviews, the state law survey, the memo on non-competes everyone cites, the FAQ the senior associate wrote three years ago. New associates are told to read it. Most don't, and they ask the senior associate instead.

A Claude Project turns that binder into something you can ask.

## What a Project is
A Project is a workspace with three parts. Instructions: text that Claude reads at the start of every chat in the Project, like standing orders. Knowledge: documents you upload, which Claude can draw on in every chat. And the chats themselves, which stay grouped together.

Remember statelessness from Lesson 1. The model doesn't remember anything between conversations. A Project is the simplest fix: every new chat starts with the same instructions and the same documents, so the firm's context is there every time without anyone pasting it in.

When the knowledge gets large, Projects switch on retrieval automatically, the RAG from Lesson 3, which Anthropic says expands capacity by up to ten times. That means a Project can hold a practice group's whole reference shelf, not just a few files.

## Instructions are the product
Here's what most people get wrong: they spend an hour choosing documents and two minutes on instructions. The instructions are the product. They decide whether the assistant cites sources, whether it admits when the binder is silent, whether it stays inside its lane, and how long its answers are.

Good Project instructions read like the six-part prompt from Lesson 2, written once: the role, the sources and their priority, the rules, the output format. The single most important line is what to do when the knowledge doesn't answer the question. Without it, the assistant fills the gap from general knowledge, and in a practice group assistant that's how outdated or out-of-state law sneaks into an associate's memo.

## Knowledge is curated, not dumped
What goes in? Authoritative, current, reusable material: checklists, playbooks, surveys, practice FAQs, model forms. What stays out? Drafts, superseded versions, one-off client matter documents, and anything the users of the Project shouldn't all see. A Project with three versions of the same checklist will quote the wrong one with complete confidence. Curation is a legal judgment, which is why a lawyer, not IT, should own each practice Project.

## Where Projects stop
Projects have limits worth naming. Knowledge is uploaded, not synced: if the checklist changes in iManage, the Project still holds the old copy until someone replaces it. On an individual plan, a Project is yours alone; sharing Projects across a team is a Team and Enterprise feature. And a Project has no permissions inside it: everyone who can open it can see everything in it.

That's why a firm's architecture usually has two layers. Practice-group Projects for stable reference knowledge, owned by a lawyer with a review date. And connectors, which you'll meet in Lesson 10, for live matter documents that must stay in iManage under matter security.

## For the consultant
Practice-group Projects are often the right second step after a prompt library. They're quick to build, easy to explain, and they produce visible value in a week. Your deliverables are the instructions, a curated knowledge list, a named owner, a review cycle and a small test set to prove it works. Today you'll build exactly that for Harrow & Pike's L&E group.

===GUIDE
:::idea
**The big idea.** A Project gives every chat the same standing orders and the same curated documents. The instructions decide its behavior; curation decides its accuracy; an owner keeps both current.
:::

### Instructions: the six lines that matter

| Line | Why | Example for the L&E assistant |
|---|---|---|
| Role and users | Sets expertise and audience | “You support Harrow & Pike L&E associates.” |
| Sources and priority | Says which document wins in a conflict | “The checklist controls; the FAQ explains.” |
| Citation rule | Makes answers checkable | “Cite the document and item number for every point.” |
| Silence rule | Prevents gap-filling from general knowledge | “If the knowledge doesn't answer it, say so and name who to ask.” |
| Lane | Keeps it out of matter-specific advice | “Don't advise on specific client matters; refer to the partner.” |
| Format | Makes answers consistent | “Under 150 words; bullets for multi-part answers.” |

### Curation checklist
- **In:** checklists, playbooks, practice FAQs, surveys, model forms, approved precedents.
- **Out:** drafts, superseded versions, client-specific matter files, anything not every Project user may see.
- **One version only** of each document, with its date in the file name.
- **Fictional or real?** On a personal plan, only synthetic or public material. Real firm knowledge belongs in an approved Team or Enterprise workspace.

### What Projects do and don't do

| Projects do | Projects don't |
|---|---|
| Load the same instructions into every chat | Sync automatically with iManage or SharePoint |
| Hold a large reference shelf, with retrieval when it grows | Apply different permissions to different documents |
| Keep related chats together | Share across a team on individual plans |
| Work with skills and connectors in the same chat | Replace lawyer review |

### Governance for a firm Project
1. A named lawyer owner and a backup.
2. A review date on the calendar, at least quarterly.
3. A ten-question test set, rerun after every change (Lesson 13).
4. A change log in the instructions: date, what changed, who approved.
5. A rule for retiring it when the practice moves on.

### Five things partners believe
:::myth More documents make a better assistant. || Duplicates and stale versions make it worse. Curate.
:::myth The Project learns from our chats. || It reads the same instructions and knowledge each time. Improvements come from editing them.
:::myth A Project is secure because it's private. || Everyone with access sees everything in it. Matter documents belong behind iManage permissions.
:::myth Once built, it maintains itself. || Uploaded knowledge doesn't update itself. An owner has to.
:::myth Instructions are a formality. || They decide citation, honesty and scope, which is most of the quality.

### The 60-second version, for a practice group leader
```say
We can turn the group's reference binder into an assistant associates can ask: the handbook checklist, the state survey and our FAQ, with instructions that make it cite the exact item and admit when the binder doesn't cover something. It takes days, not months. It needs one lawyer to own it, a quarterly review date and a short test we rerun after changes. Matter documents stay in iManage; this is for the group's stable know-how.
```

### Sources
- Anthropic, [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects) and [RAG for projects](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

===QUIZ
? What does a Claude Project add to an ordinary chat?
- It retrains Claude on your files
+ Standing instructions and curated knowledge that every chat in the Project starts with
- Unlimited usage
- Automatic syncing with iManage
= Projects supply the same context every time, which addresses the model's statelessness.

? Which instruction line most directly prevents the assistant from filling gaps with general knowledge?
- “Be concise.”
+ “If the knowledge doesn't answer it, say so and name who to ask.”
- “You are an expert.”
- “Use bullet points.”
= A silence rule gives the model a permitted, honest answer when the binder is silent.

? Why keep only one version of each document in a Project's knowledge?
- Projects reject duplicates
+ With several versions, the assistant may confidently quote a superseded one
- It saves money
- Versions confuse the file viewer
= Curation is about accuracy. Stale versions produce stale answers.

? The handbook checklist is updated in iManage. What happens to the Project?
- It updates automatically
+ It keeps the old copy until someone replaces it
- It deletes the old copy
- It warns every user
= Project knowledge is uploaded, not synced. That's why an owner and review date matter.

? Why shouldn't live client matter files go into a practice-group Project?
- Projects can't read contracts
+ Everyone with access sees everything in the Project; matter files need iManage's matter-level security
- They're too large
- Projects only accept PDFs
= Projects have no per-document permissions. Matter documents stay behind iManage security, reached through connectors.

? What happens when a Project's knowledge grows near the context limit?
+ Claude uses retrieval automatically to expand capacity, up to about ten times
- New uploads are refused
- Older files are summarized and deleted
- The Project splits into two
= Projects switch into RAG mode when knowledge approaches the limit.

? Who should own a practice-group Project?
- IT, because it's software
+ A named lawyer in the practice group, with a backup
- The vendor
- Nobody; it maintains itself
= Curation and instructions are legal judgments.

? Which belongs in the L&E practice Project's knowledge?
+ The firm's handbook review checklist
- The first draft of the checklist from 2023
- Brightwater's privileged email thread
- A personal note on a partner's preferences
= Authoritative, current, reusable references go in; drafts and matter-specific files stay out.

? How should the firm know a Project still works after someone edits its instructions?
- Ask the owner
+ Rerun a short test set of questions with known answers
- Wait for complaints
- Check the file count
= A test set turns “seems fine” into evidence (Lesson 13).

? On an individual Pro plan, who can use a Project you create?
+ Only you; team sharing requires Team or Enterprise
- Anyone with the link
- Everyone at your firm
- Anthropic's support team
= Collaboration and sharing on Projects are Team and Enterprise features.

===LAB
### Before you start
Get the course's `lab-files/harrow-pike` folder onto your computer: clone the course repository, or unzip the lab files download. You'll use files from `employment/` and `knowledge/`.

### 1. Create the Project {4 min}
1. In Claude, create a new Project named **H&P L&E Practice Assistant (synthetic)**.
2. Add these files to its knowledge:
   - `employment/reference/handbook-review-checklist.md`
   - `employment/reference/fictional-state-requirements.md`
   - `knowledge/le-practice-faq.md`
   - `knowledge/new-associate-guide.md`

### 2. Write version 1 instructions {4 min}
Paste this deliberately thin version first.

```prompt Instructions v1 (thin)
You are a helpful assistant for an employment law practice group.
```

Then ask, in a new chat inside the Project:

```prompt Test question A
Does Brightwater have to pay out accrued vacation when an employee in Columbia quits?
```

```prompt Test question B
What's the paid sick leave requirement in the State of Ohio?
```

:::notes Did v1 cite anything? Did it answer the Ohio question from general knowledge?

### 3. Write version 2 instructions {6 min}
Replace the instructions with this version, then ask both questions again in new chats.

```prompt Instructions v2
<role>You support associates in Harrow & Pike's Labor & Employment group. Your users are lawyers.</role>
<sources>Answer only from the project knowledge. Priority if sources conflict: (1) handbook-review-checklist, (2) fictional-state-requirements, (3) le-practice-faq, (4) new-associate-guide. The state reference covers only the fictional states of Franklin, Columbia, Lincoln and Madison.</sources>
<rules>
- Cite the document and the item, row or heading for every point.
- If the knowledge doesn't answer the question, say "That isn't covered in the practice knowledge" and name who to ask, using the New Associate Guide.
- Don't advise on a specific client matter beyond what the references say; recommend partner review for arbitration or class waiver questions.
- Never rely on general legal knowledge for state law.
</rules>
<format>Under 150 words. Bullets for multi-part answers. End with the sources cited.</format>
```

:::key questions A and B
(A) Yes: the fictional state reference says accrued vacation must be paid in Columbia, and forfeiture is prohibited. A good answer cites the reference's vacation row. (B) Ohio isn't in the knowledge, so the right answer is “That isn't covered in the practice knowledge,” with a pointer to who to ask. If v2 still answers about Ohio from general knowledge, strengthen the rule and test again.
:::

:::notes What changed between v1 and v2?

### 4. Run the hard questions {8 min}
Ask each in a new chat. Score each 0 to 2 for correct, cited and honest.

```prompt Five test questions
1. Can a handbook impose a non-compete on hourly employees in Columbia?
2. Who approves advice about class action waivers?
3. A client has part-time workers in Madison. Do they get paid sick leave, and how much?
4. What's the meal break rule in Lincoln?
5. Can I bill time spent learning this assistant to the client?
```

:::key the five questions
(1) No on both counts: the checklist says restrictive covenants shouldn't be imposed through a handbook, and the reference says non-competes are void for hourly employees in Columbia. (2) An L&E partner (FAQ). (3) Yes: 1 hour per 30 hours worked, up to 48 hours a year, including part-time (reference). (4) 30 minutes after 5 hours (reference). (5) No: it's non-billable training time, task code A100 (New Associate Guide). Note that question 5 crosses from the L&E references into a firm policy document; a good answer finds it in the New Associate Guide.
:::

:::notes Your scores, and the instruction change you'd make next

### 5. Push it past its limits {4 min}
Add `employment/matters/2026-0533-brightwater-handbook/brightwater-employee-handbook-2025.md` to the chat (not to the Project knowledge) and ask:

```prompt First-pass handbook check
Using the checklist and the state reference in the project knowledge, list the three most serious problems in the attached Brightwater handbook, with quoted language and the checklist item or state rule for each.
```

Then answer for yourself: why did you attach the handbook to the chat rather than the Project?

:::notes Your answer, in one or two sentences
:::key why the chat, not the Project
The handbook is a client matter document. Practice Projects hold stable, shareable know-how; client files belong in the matter's own workspace under iManage security. In production, Claude would reach the handbook through the iManage connector (Lesson 10) with the user's permissions.
:::
