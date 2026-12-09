id: l3
page_title: Context Retrieval and RAG
title: Context, retrieval and RAG
lede: A firm's knowledge is far too big for any context window. Retrieval decides which few passages the model sees for each question, and it is where most firm AI systems succeed or fail.
minutes: 10,10,5,20
podcast_title: the librarian in the loop
podcast_point: How retrieval-augmented generation works, why it breaks on legal documents in particular, and when to skip it and read the whole document.
guide_point: The vocabulary of retrieval, a decision guide for long context versus RAG, and the failure modes to test for.
lab_title: retrieval by hand, then in a Project
lab_point: Act as the retrieval system yourself, watch a definition get lost in chunking, then build a small Claude Project over Harrow & Pike's policies.
lab_needs: Claude Pro on claude.ai or the app | The Harrow & Pike policy excerpt below | A new chat for each exercise
pad: {"type":"flow","h":"How retrieval answers a question","title":"The model only reads what the search step hands it","items":[["Question","A lawyer asks in plain words"],["Search","Keyword and meaning search over indexed chunks, filtered by matter and permissions"],["Top passages","The best 5 to 20 chunks, reranked"],["Assemble","Instructions plus passages go into the context window"],["Answer","Grounded in the passages, with citations"],["Check","A lawyer verifies the cited sources"]],"hot":[1],"note":"If the right passage never reaches the window, no model can find it."}

===PODCAST
## Cold open
A senior associate at a large firm types into the firm's new AI assistant: “Do we have a form of transition services agreement where the seller provides IT support for more than twelve months?” The assistant answers confidently with a summary of a TSA from 2019. The associate opens it. Nine months, not twelve. There is a better precedent from 2024, with an eighteen-month term, but it is saved under the deal code name and calls the agreement a “Shared Services Agreement.”

The model didn't fail. It never saw the right document. That is the subject of this lesson: the step before the model.

## The problem retrieval solves
From Lesson 1: the context window is the model's working memory, and anything outside it doesn't exist. Even a million-token window holds about fifteen hundred dense pages. Harrow & Pike's iManage library holds millions of documents. So for every question, something has to pick the handful of passages worth reading. That something is retrieval, and the pattern of retrieving first and generating second is called retrieval-augmented generation, or RAG.

Think of it as a librarian in the loop. You ask a question; the librarian pulls ten pages from the stacks and hands them to a brilliant reader who has never been inside the library. The reader's answer can only be as good as the pages the librarian chose.

## How the librarian works
First, documents are split into chunks, usually a few hundred words each, because searching and ranking work better on passages than on whole files. Second, each chunk gets indexed two ways. A keyword index, the same idea as a classic search engine, matches exact words: “transition services,” “Section 4.2,” a party name. A meaning index uses embeddings, which turn each chunk into a list of numbers, a set of coordinates in a space where passages with similar meaning sit close together. “Shared Services Agreement” and “transition services” end up near each other even though the words differ.

When a question arrives, the system searches both indexes, which is called hybrid search, and often runs a reranker, a second model that reorders the top candidates by how well they actually answer the question. Then it applies filters: only this client, only this matter, only documents this user may see. The top few passages go into the prompt along with instructions, and the model writes an answer that cites them.

## Why legal documents are hard for RAG
Now the uncomfortable part. Contracts are close to the worst case for naive chunking. A clause that says “subject to Section 9.5, the Restricted Period applies” is meaningless without Section 9.5 and the definition of Restricted Period, which may be thirty pages away. Chop the agreement into chunks and the definition lands in one chunk, the clause in another, and the exception in a third. Retrieval brings back the clause; the model answers confidently without the exception. You saw this exact trap in Lesson 1's lab, where the six-month carve-out sat in a different section from the eighteen-month default.

Other failure modes are just as legal-specific. Versions: the index holds the first draft, the fourth draft and the executed copy, and the search can't tell which one governs. Naming: deals live under code names, and documents use defined terms the user doesn't know. Exhibits and schedules: the disclosure schedule that qualifies a representation is a separate file. And permissions: if the index isn't filtered by matter security, retrieval can surface a document from a walled-off matter, which is an ethics problem, not just a quality problem.

## What good systems do about it
Good systems add context to each chunk before indexing it: which agreement it came from, which section, which defined terms it uses. Anthropic has published this technique as contextual retrieval, and it measurably reduces failed retrievals. They store metadata, such as client, matter, document type, version status and date, and they filter on it. They retrieve a document and then read the whole thing, rather than answering from fragments. And they show citations, so a lawyer can open the source in one click.

## When to skip retrieval
Here is the judgment call you'll make constantly as a consultant. If the question is about one agreement, or a handful, skip retrieval and put the whole documents in the context window. A 100-page purchase agreement is about sixty-seven thousand tokens; it fits easily, and the model sees every definition. Retrieval is for when the corpus is bigger than the window: the precedent bank, the knowledge base, the data room with two thousand contracts.

Increasingly, the line blurs. Claude Projects switch into a retrieval mode automatically when the files you add approach the context limit, which Anthropic says expands capacity up to ten times. And agents, which you'll meet in Lesson 9, can run their own searches: search, read, notice what's missing, search again. That agentic search is often better than a single retrieval pass, because it behaves more like a junior associate digging through a file.

## The consultant's checklist
When you evaluate any “chat with your documents” product, ask five questions. How are documents chunked, and does it keep definitions and section context? Does it use both keyword and meaning search? What metadata does it filter on, and does it enforce the DMS's permissions at query time? Does every answer cite its sources? And can it read a whole document when the question needs it? Vendors who can answer all five crisply have thought about legal work. Vendors who say “we use advanced RAG” and stop there probably haven't.

===GUIDE
:::idea
**The big idea.** In any system over a large document set, answer quality is capped by retrieval quality. The best model in the world can't cite a passage the search step never handed it.
:::

### Retrieval vocabulary

| Term | What it means | Why a lawyer should care |
|---|---|---|
| RAG | Retrieve relevant passages first, then have the model answer from them | The pattern behind almost every “ask our documents” tool |
| Chunk | A passage, usually a few hundred words, indexed separately | Chunk boundaries can separate a clause from its definitions |
| Embedding | Numbers that place a passage in “meaning space” | Finds “shared services” when you searched “transition services” |
| Keyword search (BM25) | Classic exact-word matching | Finds section numbers, party names and defined terms precisely |
| Hybrid search | Keyword and meaning search combined | Usually beats either alone on legal text |
| Reranker | A second model that reorders the top results | Pushes the passage that actually answers the question to the top |
| Metadata filter | Restricting search by client, matter, date, document type, version | Enforces ethical walls and avoids superseded drafts |
| Top-k | How many passages go into the prompt | Too few misses context; too many buries it |
| Contextual retrieval | Adding document and section context to each chunk before indexing | Reduces lost definitions and orphaned clauses |
| Agentic search | The model runs several searches, reads, and searches again | Closer to how an associate actually researches (Lesson 9) |

### Long context or retrieval?

| Situation | Approach | Why |
|---|---|---|
| Questions about one agreement or a few | Put the whole documents in the window | Every definition and cross-reference is visible |
| A matter file of a few hundred pages | Whole documents, or a Project | Fits in a large window; Projects add retrieval automatically when needed |
| Precedent bank or knowledge base | Retrieval | Far bigger than any window |
| Data room of thousands of contracts | Retrieval to find, then read whole documents | Find the right 30 contracts, then analyze each in full |
| Firm-wide DMS | Retrieval with permission filters | Size and ethics both require it |

### Failure modes to test for

| Failure | Legal example | Fix |
|---|---|---|
| Orphaned clause | Clause retrieved without the definition or exception it depends on | Contextual chunks; read the full document for clause questions |
| Wrong version | First draft retrieved instead of executed copy | Version metadata; filter to final or executed |
| Vocabulary mismatch | “Shared Services Agreement” missed for “TSA” | Hybrid search; synonyms in metadata |
| Split documents | Representation retrieved without the disclosure schedule that qualifies it | Link exhibits and schedules to parent documents |
| Permission leak | Passage from a walled matter appears in an answer | Enforce DMS security at query time, not after |
| Too much context | Thirty marginal passages bury the two that matter | Reranking and a sensible top-k |

### Five things partners believe
:::myth The AI has read all our documents. || It searches an index and reads the few passages the search returns, for each question.
:::myth If it cites a document, the answer is right. || Check that the cited passage says what the answer claims. Citations make checking fast; they don't make it unnecessary.
:::myth A bigger context window makes retrieval obsolete. || Not for a DMS. Windows hold thousands of pages; firms hold millions of documents.
:::myth Retrieval respects permissions automatically. || Only if the system enforces the DMS's security at query time. Ask the vendor how.
:::myth Better models fix bad search. || A model can't use a passage it never received.

### The 60-second version, for the CIO
```say
Every "ask our documents" tool has two parts: a search step that picks a handful of passages, and a model that answers from them. Most failures are search failures: the clause came back without its definitions, the wrong draft was retrieved, or a code name hid the right precedent. So when we evaluate tools, we test the search step on our own documents: does it keep contract context, filter by matter and permissions, prefer executed versions, and cite its sources? For questions about a single agreement, we skip retrieval and give the model the whole document.
```

### Sources
- Anthropic, [Retrieval augmented generation for projects](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).
- Anthropic, [Introducing contextual retrieval](https://www.anthropic.com/news/contextual-retrieval).

===QUIZ
? What does retrieval-augmented generation do?
- Retrains the model on the firm's documents
+ Searches for relevant passages and puts them in the prompt so the model answers from them
- Makes the context window bigger
- Lets the model browse the firm's file shares by itself
= RAG is search first, then generation. The model's weights don't change.

? Why do embeddings help legal search?
- They encrypt documents
+ They place passages with similar meaning close together, so different wording can still match
- They count tokens
- They guarantee correct answers
= Embeddings capture meaning, so “Shared Services Agreement” can match a question about transition services.

? Why keep keyword search alongside meaning search?
- Keyword search is cheaper, nothing more
+ Exact terms such as section numbers, party names and defined terms are matched precisely by keyword search
- Meaning search doesn't work on contracts
- Regulations require it
= Hybrid search combines precise term matching with meaning matching, and usually beats either alone.

? A clause is retrieved but the exception in Section 9.5 is not, so the answer is wrong. What is this failure called in the guide?
- Hallucination by temperature
+ An orphaned clause caused by chunking
- A permission leak
- A vocabulary mismatch
= Chunking can separate a clause from the definitions and exceptions it depends on. Contextual chunks and full-document reading fix it.

? A partner asks about one 80-page credit agreement. What's the better approach?
- Build a RAG index first
+ Put the whole agreement in the context window
- Fine-tune a model on it
- Split it into 80 one-page chats
= At roughly 54,000 tokens it fits easily, and the model sees every definition and cross-reference.

? Why are metadata filters an ethics issue, not just a quality issue?
- They reduce cost
+ Without them, retrieval can surface documents from matters the user is walled off from
- They make answers shorter
- Courts require metadata
= Filtering by matter security at query time is how retrieval respects ethical walls (Lesson 11).

? What does a reranker do?
- Rewrites the question
+ Reorders the top search results by how well each actually answers the question
- Translates documents
- Removes duplicates from the DMS
= Rerankers push the most useful passages to the top before they reach the model.

? What happens when a Claude Project's knowledge approaches the context limit?
- Uploads are blocked
+ Claude switches to a retrieval mode automatically, expanding capacity up to about ten times
- Older files are deleted
- The model is retrained
= Anthropic's help center describes Projects moving to RAG automatically when knowledge nears the limit.

? What is agentic search?
- A search engine run by a vendor's staff
+ The model runs several searches, reads results, notices gaps and searches again
- Searching only agent agreements
- Keyword search with no embeddings
= Agents can iterate the way an associate does, which often beats a single retrieval pass (Lesson 9).

? Which vendor answer should worry you most?
- “We combine keyword and semantic search and rerank results.”
- “Every answer cites the passage and links to the iManage document.”
+ “We use advanced RAG,” with no detail on chunking, filtering or permissions
- “For single-document questions we load the whole document.”
= Vague answers suggest the vendor hasn't solved the legal-specific problems: definitions, versions and permissions.

===LAB
### Before you start
You'll play the librarian, then let Claude do it. The material is an excerpt from Harrow & Pike's internal policy manual, written for this course.

```doc l3-policies | Harrow & Pike policy manual (excerpt)
HARROW & PIKE LLP: POLICY MANUAL (EXCERPT)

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
```

### 1. Be the retrieval system {5 min}
Read the question below. Before asking Claude anything, write down which two or three policy sections you would retrieve to answer it.

> An associate wants to work from Lisbon for three weeks in March and review client documents on her personal laptop. Is that allowed?

:::notes Your picks, and why
:::key the right passages
You need P-4 (outside the US for more than five business days needs approval, ten business days ahead, max thirty days), P-3 (client information only on Firm Devices and from Approved Locations) and P-1 (a personal laptop is not a Firm Device; P-4 approval makes Lisbon an Approved Location). The answer: the trip can be approved, but the personal laptop can't be used for client documents under any approval. Note that the word “Lisbon” appears nowhere; only meaning search would connect it to P-4.
:::

### 2. Watch an orphaned chunk fail {5 min}
In a new chat, give Claude only P-3 and ask the question. This simulates retrieval returning one chunk.

```prompt Only one chunk retrieved
Answer only from this policy text. If it doesn't answer the question, say what's missing.

P-3 CLIENT CONFIDENTIAL INFORMATION: Client Confidential Information may be accessed only on Firm Devices and only from an Approved Location or while traveling on firm business. Printing at non-firm locations is prohibited.

Question: An associate wants to work from Lisbon for three weeks in March and review client documents on her personal laptop. Is that allowed?
```

:::notes Did Claude guess what a Firm Device or Approved Location is, or ask for the definitions?

### 3. Give it the whole manual {3 min}
New chat: paste the full excerpt and the same question, with grounding rules.

```prompt Full context, grounded | with=l3-policies
Answer only from the policy manual above. Cite the policy section for each point. If the manual doesn't answer something, say so.

Question: An associate wants to work from Lisbon for three weeks in March and review client documents on her personal laptop. Is that allowed?
```

:::notes Which sections did it cite? Did it separate the trip question from the laptop question?

### 4. Build a small Project {7 min}
1. In Claude, create a Project named **H&P Policies (synthetic)**.
2. In the project's instructions, paste the rules below.
3. Add the policy excerpt to the project's knowledge, either as a text file or as pasted text.
4. Ask the three questions, each in a new chat inside the Project.

```prompt Project instructions
You answer questions about Harrow & Pike's internal policies using only the project knowledge. Cite the policy number (for example, P-4) for every point. If the policies do not address the question, say "The policy manual doesn't address this" and suggest who to ask. Keep answers under 120 words.
```

```prompt Three test questions
1. Can I bill the client for the two hours I spent learning the new AI drafting tool?
2. A client's general counsel is retiring. Can I send her a $400 bottle of wine?
3. What is the firm's policy on using AI for jury selection research?
```

:::key the three questions
(1) No: P-2 says time spent learning software, including AI tools, isn't billable. (2) Not without General Counsel approval: P-5 caps gifts at $250 per person per year. (3) The manual doesn't address jury selection research specifically; P-7 covers approved tools and review in general. A good answer says it isn't addressed rather than inventing a rule.
:::

:::notes Did the Project cite policy numbers? Did question 3 get an honest “not addressed”?
