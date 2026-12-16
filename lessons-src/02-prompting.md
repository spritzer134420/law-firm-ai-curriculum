id: l2
page_title: Prompting for Legal Work
title: Prompting for legal work
lede: A prompt is a work assignment. Brief the model the way a good partner briefs a careful associate, and the output improves more than any model upgrade would deliver.
minutes: 7,10,5,20
podcast_title: briefing the associate
podcast_point: The six parts of a strong legal prompt, why structure and examples matter, and why the best prompts become firm assets.
guide_point: A reusable prompt anatomy, the techniques that matter most for legal work, and a template for clause review.
lab_title: build a reusable clause-review prompt
lab_point: Start from a lazy prompt, improve it in four steps against Harrow & Pike's buyer-side playbook, and save the result as the firm's first prompt asset.
lab_needs: Claude Pro on claude.ai or the app | A computer for copy and paste | A new chat for each exercise
pad: {"type":"flow","h":"Anatomy of a legal prompt","title":"Six parts, in the order a partner would brief an associate","items":[["Role and audience","Who is answering, and for whom"],["Task","The one job, stated plainly"],["Sources","The documents and playbook to rely on"],["Rules","Jurisdiction, quoting, what to do when silent"],["Output","Exact format: table, memo, redline"],["Example","One finished answer to imitate"]],"hot":[3],"note":"The model can't walk down the hall and ask what you meant."}

===PODCAST
## Cold open
Two associates get the same email from a partner at ten at night: “Take a look at the indemnity in the Falcon SPA.” The first sends back three paragraphs of general observations. The second sends a table: every limitation in the clause, the firm's position on each, the gap, and a proposed redline. Same associate talent, same clause. The difference is that the second associate guessed right about what the partner wanted.

Models face the same problem, except they can't walk down the hall and ask. Everything they know about the assignment is in the words you give them. That's what this lesson is about: writing the assignment.

## Why prompts matter so much
Remember from Lesson 1 that post-training teaches a model to follow instructions. That's a gift and a trap. The model will do what you ask, and only what you ask. If you ask it to “review” a clause, it has to guess what review means: a summary, a risk rating, a redline, a negotiation strategy. It picks the most likely interpretation, which is usually the most generic one.

Prompting isn't a bag of magic words. It's the same skill as writing a good assignment memo, and lawyers are already good at that. The six parts I'm about to describe will feel familiar, because they're what a careful partner includes without thinking.

## The six parts
First, role and audience. Tell the model who it is and who will read the answer. “You are a senior M&A associate at a buyer-side firm. The reader is the deal partner, who has five minutes.” Role sets the level of expertise; audience sets the length and the vocabulary.

Second, the task. One job, stated plainly. “Identify every limitation on the Buyer's indemnification rights and compare each to our playbook.” If you have three jobs, consider three prompts.

Third, sources. Give the model the material it should rely on, and say so. The clause, the playbook, the term sheet. Then say what to do if the answer isn't in them. This is grounding from Lesson 1, and it's the single biggest quality lever you have.

Fourth, rules. Jurisdiction. Which side you represent. “Quote the exact clause language for every point.” “If the clause is silent on something the playbook covers, write ‘not addressed’ rather than assuming.” “Do not describe what is market unless the playbook says so.” Rules are where legal judgment goes into the prompt.

Fifth, output format. Lawyers underrate this one. If you want a table with six named columns, say so and name the columns. If you want a redline, show what a redline looks like. A defined format makes answers comparable across documents, across associates and across days, which matters enormously once you're reviewing fifty agreements instead of one.

Sixth, an example. One finished row of the table, or one model paragraph. Examples teach style and depth faster than any description. Be careful, though: models imitate examples closely, so a single example about a basket will make every row sound like it's about a basket. Use an example that shows the form, not the content.

## Structure and order
Two techniques make long prompts work much better. The first is to separate material from instructions, using headings or simple tags like a playbook section and a clause section. Claude in particular responds well to XML-style tags, but any clear labeling helps. The model then knows which text is the document and which text is your instruction, which also protects you when a document contains text that looks like an instruction.

The second is order. Put long documents first and your question at the end. Anthropic's own guidance says that queries placed after long documents tend to get better answers. It mirrors how you'd brief a person: here's the file, now here's what I need.

## Make it show its work
For analysis, ask the model to pull the relevant quotes first and then reason from them. Quote first, analyze second. It anchors the analysis in the text and makes your review faster, because you can check each quote against the document in seconds.

You can also ask it to think through the problem before answering, or to list the issues before ranking them. Reasoning models do some of this on their own, but an explicit sequence still helps on multi-step legal questions.

## Avoid leading the witness
Models tend to agree with the person asking. If you write “confirm this cap is market,” you'll often get a confirmation. Ask neutral questions. Better still, ask for the strongest argument on each side, or ask the model to tell you what in the clause is worst for your client. Give it explicit permission to say it doesn't know. That one sentence reduces made-up answers noticeably.

## Iterate, then save
Your first prompt is a draft. Run it, read the output like a supervising attorney, and note what's wrong. Then fix the prompt, not just the output. If it missed the materiality scrape, add a line to the rules. If it rambled, tighten the format. After three or four rounds you'll have something that works on the next clause, not only this one.

And that's the moment it becomes an asset. A prompt that reliably reviews indemnification provisions against the firm's playbook is firm know-how, just like a precedent. It deserves an owner, a version number, a note on what it's been tested against and where it fails. Many firms start their AI programs exactly here, with a prompt library maintained by knowledge management. In Lesson 8 you'll see how those prompts grow up into skills, which package instructions, examples and reference files so they load automatically.

## For the consultant
When you walk into a firm, a prompt library is one of the fastest wins you can deliver. It costs nothing in software, it teaches lawyers how the tools behave, and it surfaces the workflows worth automating later. Today's lab builds the first entry in Harrow & Pike's library.

===GUIDE
### The six parts, with a legal example

| Part | What to write | Example for indemnity review |
|---|---|---|
| Role and audience | Expertise level and who will read it | Senior M&A associate, buyer side; reader is the deal partner with five minutes |
| Task | One job, stated plainly | Identify every limitation on Buyer's indemnification rights and compare each to our playbook |
| Sources | The material to rely on, labeled | The clause in clause tags; the playbook in playbook tags |
| Rules | Side, jurisdiction, quoting, silence, no invented market data | Quote clause language for each point; write “not addressed” when silent; Delaware law |
| Output | Exact format with named parts | Table: Issue, Clause language, Playbook position, Gap, Proposed redline, Risk |
| Example | One finished unit showing the form | One completed table row on a different issue |

:::idea
**The big idea.** A prompt is an assignment memo. Everything the model knows about the job is in your words, so the skills that make a lawyer good at delegating make them good at prompting.
:::

### Techniques that matter most for legal work

| Technique | What it does | When to use it |
|---|---|---|
| Grounding with a fallback | Restricts answers to the sources and gives a permitted way to say “not addressed” | Every document task |
| Labeled sections or XML tags | Keeps documents separate from instructions | Any prompt with pasted material |
| Long material first, question last | Improves answers on long inputs | Agreements, data room excerpts, transcripts |
| Quote first, then analyze | Anchors reasoning in text and speeds verification | Clause review, deposition summaries |
| Named output format | Makes results comparable across documents and people | Anything reviewed at volume |
| One example | Teaches form and depth | Tables, memos, redlines |
| Neutral questions | Reduces the model's tendency to agree | Any judgment call |
| Permission to be unsure | Reduces invented answers | Research and factual questions |

### A clause-review template you can reuse

```prompt Template: playbook-based clause review
<role>You are a senior [practice] associate at a law firm representing the [party]. Your reader is the supervising partner.</role>

<playbook>
[Paste the firm's positions for this clause type]
</playbook>

<clause>
[Paste the clause]
</clause>

<task>Identify every provision in the clause that the playbook addresses, and every provision that departs from the playbook.</task>

<rules>
- Quote the exact clause language for each point.
- If the clause is silent on a playbook item, write "Not addressed" and flag it.
- Do not describe market practice unless the playbook does.
- If you are unsure how to read the clause, say so.
</rules>

<format>A table with columns: Issue | Clause language | Playbook position | Gap | Proposed redline | Risk (High, Medium, Low). Then three sentences for the partner on the most important gaps.</format>
```

### Common mistakes
- **One word tasks.** “Review,” “summarize” and “analyze” each mean five different things. Say which one.
- **Leading questions.** “Confirm this is standard” invites a yes. Ask what is worst for your client instead.
- **Fixing the output instead of the prompt.** If you hand-edit every answer, the next run makes the same mistake.
- **Examples that are too specific.** The model copies them. Show the form, not the content.
- **Confidential facts in consumer accounts.** Practice with synthetic material; real matters belong only in tools the firm has approved under its commercial terms (Lesson 12).

### Five things partners believe
:::myth There's a secret phrase that unlocks better answers. || Clarity beats tricks. The six parts do more than any magic wording.
:::myth Longer prompts confuse the model. || Long, well-organized prompts with labeled sources usually perform better than short vague ones.
:::myth If the answer is wrong, the model is bad. || Often the assignment was ambiguous. Check the prompt before blaming the model.
:::myth Prompts are personal habits, not firm assets. || A tested prompt is know-how. It deserves an owner, a version and a place in a library.
:::myth Once a prompt works, it works forever. || New models and new documents change behavior. Retest prompts when anything changes.

### The 60-second version, for a practice group leader
```say
The quality gap between lawyers using AI well and lawyers using it badly is mostly about how they write the assignment. A good prompt names the role, the task, the sources, the rules, the format and gives one example, exactly like a good assignment memo. Our best prompts should become shared firm assets with owners and version numbers, the same way we treat precedents. That library is cheap, fast to build, and it becomes the foundation for the automated workflows we'll build later.
```

### Sources
- Anthropic, [Prompt engineering overview](https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview), including guidance on XML tags, examples, long-context ordering and letting Claude think.

===QUIZ
? A partner writes “Review the indemnity.” What is the main problem with that prompt?
- It's too short for the model to process
+ “Review” could mean a summary, a risk rating, a redline or a strategy, so the model guesses, usually generically
- Models can't analyze indemnification provisions
- It doesn't use XML tags
= Ambiguous verbs force the model to pick the most likely interpretation, which is usually the most generic one. Name the task.

? Which part of a prompt does the most to reduce hallucinated answers about a document?
- The role
+ Sources plus a rule telling the model what to do when the sources are silent
- A longer output format
- Asking it to be confident
= Grounding in the provided text, with a permitted “not addressed” answer, gives the model a truthful option when the document is silent.

? Why ask the model to quote the clause before analyzing it?
- Quotes make the answer longer
+ It anchors the analysis in the text and lets a reviewer verify each point quickly
- Models can't analyze without quoting
- It lowers the temperature
= Quote first, analyze second keeps reasoning tied to actual language and makes supervision faster.

? You paste a 40-page agreement and ask a question. Where should the question go?
- At the very top, before the agreement
+ After the agreement, at the end of the prompt
- In a separate chat
- It makes no difference
= Anthropic's guidance is that queries placed after long documents tend to produce better answers.

? Your prompt includes one example row about the basket. Every row the model returns now talks about baskets. What happened?
- The model is broken
+ Models imitate examples closely; the example should show the form, not specific content
- The temperature was too low
- The playbook was missing
= Examples are powerful. Use one that demonstrates structure and depth without steering the substance.

? Which question is least likely to produce a biased answer?
- “Confirm this cap is market.”
- “This cap is fine, right?”
+ “What in this clause is worst for the Buyer, and why?”
- “Explain why this cap is acceptable.”
= Models tend to agree with the asker. Neutral or adversarial questions surface real problems.

? A prompt keeps missing the materiality scrape. What's the best fix?
- Edit each output by hand
+ Add a rule or playbook item to the prompt so every future run checks for it
- Switch to a different model immediately
- Ask the same prompt again until it appears
= Fix the prompt, not the output. Improvements then carry forward to every clause.

? What turns a good prompt into a firm asset?
- Sharing it in a group chat
+ An owner, a version, notes on what it was tested against and where it fails, kept in a shared library
- Making it as long as possible
- Writing it in all capitals
= Tested prompts are know-how, managed like precedents. They later become skills (Lesson 8).

? Why separate documents from instructions with labeled sections or tags?
- It's required by law
+ The model can tell material from instructions, which improves accuracy and guards against text in a document being treated as an instruction
- Tags make the prompt shorter
- Models ignore unlabeled text
= Clear separation helps the model use each part correctly and limits the effect of instructions hidden in documents.

? Where should a lawyer practice prompting on real client agreements?
- Any free chatbot, as long as names are removed
- Their personal Claude Pro account
+ Only in tools the firm has approved under commercial terms; practice on synthetic material elsewhere
- Nowhere; real documents can never be used with AI
= Confidentiality duties follow the client's information. Consumer accounts are for synthetic practice; approved enterprise tools are for client work (Lesson 12).

===LAB
### Before you start
You'll improve one prompt in four steps and watch the output change. The clause comes from the seller's first draft of the Project Falcon stock purchase agreement: Meridian Logistics Holdings, Harrow & Pike's client, is buying Calloway Freight Systems for $240 million. Everything here is synthetic.

```doc l2-clause | Section 9.4, Limitations on Indemnification (seller draft)
9.4 Limitations on Indemnification.
(a) Deductible. Sellers shall not be liable under Section 9.2(a) unless and until the aggregate amount of Losses exceeds one percent (1%) of the Purchase Price (the "Deductible"), and then only to the extent such Losses exceed the Deductible.
(b) Cap. The aggregate liability of Sellers under Section 9.2 shall not exceed ten percent (10%) of the Purchase Price (the "Cap"); provided that the Cap shall not apply to Losses arising from Intentional Fraud.
(c) Survival. The representations and warranties of the parties shall survive the Closing until the date that is twelve (12) months after the Closing Date.
(d) Knowledge. Sellers shall not be liable for any Losses arising from a breach of any representation or warranty if Buyer had knowledge of such breach at or prior to the Closing.
(e) Exclusive Remedy. From and after the Closing, the indemnification provided in this Article IX shall be the sole and exclusive remedy of Buyer for any and all claims arising out of or relating to this Agreement, other than claims for Intentional Fraud.
(f) Definitions. "Intentional Fraud" means actual and intentional fraud by a Seller with respect to the making of the representations and warranties in Article III, with the specific intent to deceive Buyer, as finally determined by a court of competent jurisdiction. "Purchase Price" means $240,000,000.
```

```doc l2-playbook | Harrow & Pike buyer-side indemnity playbook (excerpt)
HARROW & PIKE LLP: BUYER-SIDE INDEMNIFICATION POSITIONS (corporate group, excerpt)
1. Basket: tipping basket of no more than 0.5% of Purchase Price. Once exceeded, recovery from the first dollar. Reject deductibles.
2. General cap: at least 15% of Purchase Price for general representations.
3. Fundamental representations (organization, authority, capitalization, title, brokers) and tax: capped at Purchase Price, not the general cap.
4. Survival: general representations 18 months; fundamental and tax representations until 60 days after the applicable statute of limitations.
5. Materiality scrape: double scrape (materiality qualifiers disregarded both for determining breach and for calculating Losses).
6. Sandbagging: Buyer's knowledge must not limit recovery (pro-sandbagging). Reject anti-sandbagging language.
7. Fraud: carve out "fraud" broadly from caps, survival limits and exclusive remedy. Resist definitions limited to "intentional" fraud in the representations or requiring a final court determination.
8. Exclusive remedy: acceptable if it carves out fraud, equitable relief and purchase price adjustments.
```

### 1. The lazy baseline {3 min}
In a new chat, paste the clause with this prompt.

```prompt Prompt 1, lazy | with=l2-clause
Review this indemnification clause.
```

:::notes What did you get? Summary, risks, advice? Whose side was it on?

### 2. Add role, task and sources {5 min}
New chat. This version adds who's asking, for whom, and the playbook.

```prompt Prompt 2, role + task + sources | with=l2-playbook,l2-clause
You are a senior M&A associate at Harrow & Pike LLP, representing the Buyer, Meridian Logistics Holdings. Your reader is the deal partner. Using the playbook and the clause above, identify every way the clause departs from the playbook.
```

:::notes How many departures did it find? Did it mention anything the clause leaves out?

### 3. Add rules, structure and format {6 min}
New chat. Now the prompt labels its sources, sets rules and names the output.

```prompt Prompt 3, full structure (playbook and clause included)
<role>You are a senior M&A associate at Harrow & Pike LLP representing the Buyer, Meridian Logistics Holdings. Your reader is the deal partner, who has five minutes.</role>

<playbook>
HARROW & PIKE LLP: BUYER-SIDE INDEMNIFICATION POSITIONS (corporate group, excerpt)
1. Basket: tipping basket of no more than 0.5% of Purchase Price. Once exceeded, recovery from the first dollar. Reject deductibles.
2. General cap: at least 15% of Purchase Price for general representations.
3. Fundamental representations (organization, authority, capitalization, title, brokers) and tax: capped at Purchase Price, not the general cap.
4. Survival: general representations 18 months; fundamental and tax representations until 60 days after the applicable statute of limitations.
5. Materiality scrape: double scrape (materiality qualifiers disregarded both for determining breach and for calculating Losses).
6. Sandbagging: Buyer's knowledge must not limit recovery (pro-sandbagging). Reject anti-sandbagging language.
7. Fraud: carve out "fraud" broadly from caps, survival limits and exclusive remedy. Resist definitions limited to "intentional" fraud in the representations or requiring a final court determination.
8. Exclusive remedy: acceptable if it carves out fraud, equitable relief and purchase price adjustments.
</playbook>

<clause>
9.4 Limitations on Indemnification.
(a) Deductible. Sellers shall not be liable under Section 9.2(a) unless and until the aggregate amount of Losses exceeds one percent (1%) of the Purchase Price (the "Deductible"), and then only to the extent such Losses exceed the Deductible.
(b) Cap. The aggregate liability of Sellers under Section 9.2 shall not exceed ten percent (10%) of the Purchase Price (the "Cap"); provided that the Cap shall not apply to Losses arising from Intentional Fraud.
(c) Survival. The representations and warranties of the parties shall survive the Closing until the date that is twelve (12) months after the Closing Date.
(d) Knowledge. Sellers shall not be liable for any Losses arising from a breach of any representation or warranty if Buyer had knowledge of such breach at or prior to the Closing.
(e) Exclusive Remedy. From and after the Closing, the indemnification provided in this Article IX shall be the sole and exclusive remedy of Buyer for any and all claims arising out of or relating to this Agreement, other than claims for Intentional Fraud.
(f) Definitions. "Intentional Fraud" means actual and intentional fraud by a Seller with respect to the making of the representations and warranties in Article III, with the specific intent to deceive Buyer, as finally determined by a court of competent jurisdiction. "Purchase Price" means $240,000,000.
</clause>

<task>Identify every point where the clause departs from the playbook, and every playbook item the clause does not address.</task>

<rules>
- First, list the exact clause language relevant to each playbook item. Then analyze.
- Quote clause language for every point.
- If the clause is silent on a playbook item, write "Not addressed" and explain why that matters.
- Do not describe market practice; use only the playbook.
- If a provision is ambiguous, say so.
</rules>

<format>A table with columns: Issue | Clause language | Playbook position | Gap | Proposed redline | Risk (High, Medium, Low). Then three sentences for the partner on the two most important gaps.</format>
```

The playbook and the clause are already inside this prompt, so one copy gets everything.

:::key what a strong answer catches
Eight items. (1) Deductible of 1%, not a tipping basket of 0.5%. (2) Cap of 10%, below the 15% floor. (3) The cap applies to fundamental and tax reps too; only Intentional Fraud is carved out. (4) Survival is 12 months for everything, including fundamental and tax reps. (5) Materiality scrape: not addressed, which is a gap for the buyer. (6) Anti-sandbagging in 9.4(d), directly against the playbook. (7) Fraud is narrowed to “Intentional Fraud,” limited to Article III reps, requiring specific intent and a final court determination. (8) Exclusive remedy carves out Intentional Fraud only, not equitable relief or purchase price adjustments. Most lazy prompts find four or five; the structured prompt should find all eight, with the scrape flagged as “Not addressed.”
:::

:::notes Which of the eight did Prompt 3 catch that Prompt 2 missed?

### 4. Test it on a different clause {4 min}
A prompt that only works on one clause isn't an asset. Run Prompt 3 again in a new chat with this buyer-friendlier revision, and check that it doesn't invent problems.

```doc l2-clause-b | Section 9.4, revised draft (for the generalization test)
9.4 Limitations on Indemnification.
(a) Basket. Sellers shall not be liable under Section 9.2(a) unless the aggregate amount of Losses exceeds one-half of one percent (0.5%) of the Purchase Price, in which event Sellers shall be liable for all Losses from the first dollar.
(b) Cap. The aggregate liability of Sellers under Section 9.2(a) shall not exceed fifteen percent (15%) of the Purchase Price; provided that Losses arising from breaches of Fundamental Representations or Tax Representations, or from Fraud, shall be subject to a cap equal to the Purchase Price.
(c) Survival. General representations survive for eighteen (18) months after Closing. Fundamental Representations and Tax Representations survive until sixty (60) days after expiration of the applicable statute of limitations.
(d) Materiality. For purposes of determining whether a breach has occurred and the amount of Losses, any materiality qualifier shall be disregarded.
(e) Exclusive Remedy. Except for claims of Fraud, claims for specific performance or injunctive relief, and adjustments under Section 2.4, this Article IX is Buyer's exclusive remedy after Closing.
```

:::key the revised clause
This version matches the playbook on the basket, the 15% general cap, fundamental and tax treatment, the survival periods, the double scrape and the exclusive remedy. A good answer finds three real gaps. (1) Sandbagging isn't addressed. (2) Section 9.4(b) puts Fraud under the Purchase Price cap, but playbook item 7 says fraud should be carved out of caps entirely. (3) The survival periods in 9.4(c) don't carve out fraud, which item 7 also requires. Points about undefined terms (what “Fraud” or “Fundamental Representations” mean, since the excerpt doesn't include the definitions) are fair questions to raise, but they're clarifications, not departures. If the model presents clarifications as departures from the playbook, or reports problems that aren't there, add a rule: “Separate departures from the playbook from questions about undefined terms, and if the clause meets the playbook, say so.”
:::

### 5. Save it as a firm asset {2 min}
Write the prompt card that would go in Harrow & Pike's prompt library.

:::notes Prompt card: name, owner, version, what it's for, tested against (both clauses), known limits, date
