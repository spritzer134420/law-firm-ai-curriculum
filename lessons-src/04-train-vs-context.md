id: l4
page_title: Train or Build a Context Layer
title: Train, fine-tune or build a context layer
lede: Sooner or later a vendor will offer to train a model on the firm's documents. Here is why the answer is almost always no, and what to build instead.
minutes: 10,10,5,18
podcast_title: don't teach it, hand it over
podcast_point: Three ways to make a model know your firm: train one, fine-tune one, or build a context layer around one. What each costs, and why ethical walls settle the question for most firms.
guide_point: A decision table, the questions to ask a vendor who says “trained on your data,” and the narrow cases where fine-tuning does make sense.
lab_title: answer the $1.2 million pitch
lab_point: Use Claude as a sparring partner to evaluate a vendor's offer to build a private Harrow & Pike model, then draft the managing partner's recommendation.
lab_needs: Claude Pro on claude.ai or the app | The vendor pitch below | About 18 minutes
pad: {"type":"compare","h":"Three ways to make a model know your firm","title":"More dots means more favorable for a 650-lawyer firm","cols":["Train from scratch","Fine-tune a model","Build a context layer"],"win":2,"rows":[["Up-front cost",["1|Millions in compute plus a research team","3|Thousands to six figures per run","4|Software, setup and integration"]],["Time to value",["1|Many months","3|Weeks to months, repeated","5|Days to weeks"]],["Keeps up with new models",["1|Frozen at training","2|Redo for each new base model","5|Swap the model underneath"]],["Knowledge stays current",["1|Snapshot","1|Snapshot","5|Reads today's documents"]],["Ethical walls and deletion",["1|Can't wall off what's in the weights","1|Same problem","5|Enforced at retrieval"]],["Cites its sources",["2|Only with retrieval added","2|Only with retrieval added","5|Answers point to documents"]]],"note":"Don't teach the model your documents. Hand it the right ones."}

===PODCAST
## Cold open
In March 2023, Bloomberg published a paper describing BloombergGPT, a fifty-billion-parameter model trained largely on four decades of Bloomberg's own financial data. It was a serious project: hundreds of top-end GPUs running for weeks, a compute bill outside estimates put in the millions of dollars, and a dataset few organizations on earth could assemble. On financial tasks it beat open models of similar size.

Then GPT-4 arrived. Researchers who later compared them found that the general-purpose model, with no special financial training, matched or beat BloombergGPT on many of the same financial tasks. Bloomberg didn't do anything wrong. The frontier simply moved faster than any single organization's training run could.

Keep that story in mind the first time a vendor tells a managing partner, “We'll build you your own model, trained on your documents.”

## Three ways to make a model know your firm
There are three options, and they get confused all the time.

Option one: train a model from scratch. You assemble hundreds of billions of tokens, rent or buy serious compute, hire a research team, and produce a model of your own. That is what model makers do. For a law firm, even a very large one, it is not a realistic option, and nobody serious recommends it.

Option two: fine-tune an existing model. You take a model someone else trained and continue training it on your examples, usually thousands of carefully prepared input-and-output pairs. Fine-tuning changes the weights, which changes behavior. It's good at teaching style, format and narrow tasks. It's much worse at teaching facts, and that distinction matters.

Option three: build a context layer. The model's weights never change. Instead you build the system around it: retrieval over the firm's documents, standing instructions, prompt libraries and skills, connectors into iManage and Microsoft 365, and review steps. For every question, the layer hands the model the right material. This is what the rest of this course teaches.

## Why fine-tuning facts goes wrong
Here's the core problem. Fine-tuning a model on Harrow & Pike's documents bakes a snapshot of those documents into the weights. Three consequences follow, and each one alone is serious for a law firm.

First, the knowledge goes stale the day training ends. The firm closes deals every week. A context layer reads today's documents; a fine-tuned model knows last quarter's.

Second, the model can't cite. Knowledge in the weights has no address. Ask where an answer came from and the model can only guess, which, as you learned in Lesson 1, is exactly how hallucinated citations happen. Lawyers need answers that point to documents.

Third, and decisive: ethical walls. Suppose the firm represents Client A, and a screened team represents a party adverse to Client A's affiliate. In iManage, the walled matter is invisible to the screened lawyers. In a retrieval system, the same security is enforced when searching: the documents never reach the model for those users. But once Client A's documents are in the weights of a shared model, there's no way to wall them off. Every user queries the same weights. You also can't delete one client's information on request, or return a client's file at the end of an engagement, without retraining.

That last argument usually ends the conversation with a general counsel.

## When fine-tuning does make sense
Fine-tuning isn't useless. It makes sense for behavior rather than knowledge. A model that must produce output in one exact format thousands of times a day. A small, fast model trained to classify documents by type for a review platform. A model adapted to run cheaply inside the firm's own environment. Legal tech vendors do this too: in 2024, Harvey worked with OpenAI on a custom-trained case law model, adding the equivalent of ten billion tokens of case law, and reported that attorneys at ten large firms preferred its output over GPT-4's in the vast majority of side-by-side tests. More recently, both Harvey and Thomson Reuters have announced models of their own.

Notice who's doing it: vendors with massive public legal corpora, research teams and a product sold to thousands of customers. That economics doesn't transfer to a single firm with private, permissioned client documents.

## What the context layer buys you
The context layer has a quieter advantage: it outlives the model. When a better model ships, and one ships every few months, the firm swaps the model underneath and keeps everything else: the indexed documents, the instructions, the skills, the connectors, the test sets. Firms that invested in a custom model have to start again.

So the consultant's position is clear and defensible. Build the context layer on top of strong commercial models. Keep the firm's knowledge in the firm's systems, governed by the firm's permissions. Revisit fine-tuning only for narrow behavioral tasks, and only when a test set shows the context layer can't get there.

## For the consultant
Expect the pitch to sound impressive: “a private model that knows your twenty years of work.” Your job is to translate it into the three questions that matter. Is it training or retrieval? How are permissions and ethical walls enforced? What happens when the next model generation arrives? Today's lab rehearses exactly that conversation.

===GUIDE
:::idea
**The big idea.** Fine-tuning changes how a model behaves; retrieval changes what it knows for each question. Firm knowledge is private, permissioned and changing daily, so it belongs in a context layer, not in model weights.
:::

### The three options at a glance

| | Train from scratch | Fine-tune | Context layer |
|---|---|---|---|
| What changes | A new model's weights | An existing model's weights | Nothing in the model; the system around it |
| Data needed | Hundreds of billions of tokens | Thousands of curated examples | The documents you already have |
| Good at | Being a model company | Style, format, narrow classification, small fast models | Firm knowledge, current facts, citations, permissions |
| Weak at | Everything else, for a firm | Facts, freshness, citations, ethical walls | Needs good retrieval and governance |
| When the next model ships | Start over | Re-run fine-tuning | Swap the model |

### Why ethical walls settle it
- In iManage, a walled matter is invisible to screened users. A retrieval layer enforces the same security when it searches, so walled documents never reach the model for those users.
- In a fine-tuned model, every user queries the same weights. There is no way to hide one client's information from one user.
- Deleting or returning a client's information means retraining, not deleting a file.
- Knowledge in the weights can't be cited, so answers can't be checked against sources.

### Questions for a vendor who says “trained on your data”
1. Does your system change model weights using our documents, or retrieve from them at query time?
2. If weights change: how do you enforce matter-level security and ethical walls between users?
3. How do we remove one client's data if the engagement ends or the client asks?
4. Which base model is underneath, and what happens when a better one ships?
5. Do answers cite the specific documents they rely on?
6. Is our data used to improve models for your other customers?
7. Can you show results on a test set built from our own work (Lesson 13)?

### When fine-tuning is worth considering
- The task is narrow and repetitive, like classifying document types or extracting a fixed set of fields.
- Output format must be identical every time, at high volume.
- A small, cheap or self-hosted model has to do the job.
- A test set proves prompting, skills and retrieval can't reach the required quality.

### Five things partners believe
:::myth Our own model would know our precedents. || It would know a stale snapshot it can't cite, shared with every user regardless of ethical walls.
:::myth Fine-tuning is how you make AI accurate on legal facts. || Grounding in retrieved sources is how. Fine-tuning mainly shapes behavior and format.
:::myth Big vendors fine-tune, so we should too. || Vendors spread the cost across thousands of customers and train on public law. A firm's private client data is a different problem.
:::myth A custom model is a lasting asset. || New base models arrive every few months. The context layer, the skills and the test sets are the lasting assets.
:::myth Building a context layer means building software from scratch. || Much of it is configuration: Projects, skills, connectors to iManage and Microsoft 365, and governance (Lessons 7 to 12).

### The 60-second version, for the managing partner
```say
We shouldn't train or fine-tune a model on our client documents. It would bake in a snapshot that goes stale, it couldn't cite where its answers came from, and most importantly we couldn't enforce ethical walls or delete a client's information, because every user would query the same model. Instead we build a context layer: strong commercial models that read the right firm documents at the moment of each question, filtered by the same permissions as iManage. When a better model ships, we swap it in and keep everything we've built.
```

### Sources
- Wu et al., [BloombergGPT: A Large Language Model for Finance](https://arxiv.org/abs/2303.17564) (2023); Li et al., [Are ChatGPT and GPT-4 General-Purpose Solvers for Financial Text Analytics?](https://arxiv.org/abs/2305.05862) (2023).
- OpenAI, [Harvey customer story](https://openai.com/index/harvey/): custom-trained case law model, 10 billion tokens, preference results.
- Bloomberg Law, [Legal tech AI firms shift away from Anthropic, OpenAI reliance](https://news.bloomberglaw.com/legal-ops-and-tech/legal-tech-ai-firms-shift-away-from-anthropic-openai-reliance) (Harvey's Tenet, Thomson Reuters' model).

===QUIZ
? What's the key difference between fine-tuning and retrieval?
- Fine-tuning is cheaper in every case
+ Fine-tuning changes the model's weights; retrieval hands the model documents at question time without changing it
- Retrieval only works with open-weight models
- They are the same thing
= Fine-tuning alters behavior through training. Retrieval supplies knowledge per question.

? Why is fine-tuning a poor way to teach a firm's precedents?
- Models can't read contracts
+ The knowledge becomes a stale snapshot that can't be cited or permissioned
- Fine-tuning is illegal for law firms
- It makes the model slower
= Precedents change, answers need sources, and access must follow matter security.

? What makes ethical walls the decisive argument?
- Walls only apply to litigation
+ Every user queries the same weights, so a fine-tuned model can't hide one client's information from screened lawyers
- Walls are enforced automatically by the model
- Retrieval systems can't enforce walls either
= Retrieval can filter by matter security at search time. Weights can't be filtered per user.

? What did researchers find when they compared BloombergGPT with GPT-4 on financial tasks?
- BloombergGPT won every task
+ GPT-4, with no special financial training, matched or beat it on many of the tasks
- Neither model could do financial analysis
- GPT-4 refused the tasks
= The general frontier moved faster than one organization's custom training run.

? For which task is fine-tuning most reasonable?
- Teaching the model all of the firm's deal history
+ Training a small model to classify thousands of documents by type in a fixed format
- Answering questions about this week's closings
- Replacing citation checking
= Narrow, repetitive behavioral tasks are where fine-tuning earns its cost.

? A better base model is released. What happens to a context-layer system?
+ The firm swaps the model underneath and keeps its documents, skills, connectors and tests
- Everything must be rebuilt
- The context layer stops working
- The firm must fine-tune the new model first
= The context layer is model-agnostic, which is why it outlives any single model.

? Which vendor question best tests a “trained on your data” claim?
- “Is your interface easy to use?”
+ “Do you change model weights with our documents, or retrieve from them at query time?”
- “How many lawyers use your product?”
- “What color is the logo?”
= The answer tells you whether you're buying fine-tuning (with its walls problem) or retrieval.

? Why do legal tech vendors sometimes fine-tune when firms shouldn't?
- Vendors don't care about accuracy
+ Vendors train on large public legal corpora and spread the cost across thousands of customers
- Fine-tuning is free for vendors
- Firms are forbidden from fine-tuning
= The economics and the data (public law versus private client files) are different.

? A client asks the firm to return or destroy its information at the end of the engagement. Which design makes that straightforward?
- A model fine-tuned on all client files
+ A context layer where documents stay in the DMS and can be removed from the index
- A model trained from scratch
- None; it's impossible either way
= Documents in an index can be deleted. Information spread across weights can't be cleanly removed.

? What is the consultant's default recommendation for a 650-lawyer firm?
- Train a firm model from scratch
- Fine-tune on every practice group's documents
+ Build a context layer on strong commercial models, and revisit fine-tuning only for narrow tasks proven necessary by tests
- Avoid AI until models stop changing
= It's cheaper, current, citable, permissioned and survives model upgrades.

===LAB
### The scenario
Harrow & Pike's managing partner forwards you an email from a vendor and asks for your view by Friday. Everything below is fictional.

```doc l4-pitch | The vendor's pitch email
From: Jordan Vale, Chief Revenue Officer, LexForge AI
To: Managing Partner, Harrow & Pike LLP
Subject: Your own private AI model

Thanks for the time last week. As discussed, LexForge will build Harrow & Pike a private large language model trained on your firm's entire knowledge base: twenty years of precedents, memos, briefs and deal documents from iManage.

What you get:
- "HP-LLM," a model that knows your firm's work and speaks in your voice.
- Fine-tuning on approximately 4 million documents, completed in 14 weeks.
- Hosting in our secure cloud, available to all 650 attorneys.
- Quarterly retraining to incorporate new work product.

Investment: $1.2 million for the build, plus $35,000 per month for hosting and retraining.

Why it beats generic AI: generic models don't know your precedents. HP-LLM will. Several AmLaw 200 firms are in discussions with us.
```

### 1. Get the questions right {4 min}
In a new chat, paste the pitch and ask for the questions you'd need answered.

```prompt Questions to ask | with=l4-pitch
I advise law firms on AI infrastructure. Above is a vendor pitch sent to a 650-lawyer firm with corporate and labor and employment practices that uses iManage. List the ten most important questions the firm should ask before considering this, grouped under: technical approach, ethics and confidentiality, cost and lock-in, and evidence of quality. For each, give one sentence on why it matters.
```

:::key the questions that matter most
Look for: training versus retrieval; how ethical walls and matter security work inside one shared model; how a client's data is removed; whether the model cites sources; which base model it's built on and what happens when better ones ship; whether quarterly retraining means answers are up to three months stale; data use for other customers; independent test results on the firm's own tasks; total cost over three years (about $2.46 million: $1.2M plus $35,000 × 36); and exit terms.
:::

:::notes Which questions did Claude raise that you wouldn't have?

### 2. Make the vendor's best case {4 min}
A good advisor can argue the other side. In the same chat:

```prompt Steelman, then rebut
Now make the strongest honest case for buying HP-LLM, as the vendor's best salesperson would. Then rebut each point from the firm's perspective. Keep each point to two sentences.
```

:::notes Which vendor argument was hardest to rebut?

### 3. The freshness test {4 min}
This shows in two minutes why a context layer stays current. New chat:

```prompt Knowledge that changes on Tuesday
Here is our firm's precedent note, version 1 (January): "For buyer-side deals, Harrow & Pike's standard survival period for general representations is 12 months."

Here is version 2 (issued Tuesday, after the corporate group updated its playbook): "Effective immediately, the standard survival period for general representations is 18 months. Version 1 is superseded."

Using only the current version, what survival period should an associate propose today? Then explain, in three sentences, how a model fine-tuned on version 1 in January and retrained quarterly would answer the same question on Wednesday.
```

:::notes Write the one sentence you'd say to the managing partner about freshness.

### 4. Draft the recommendation {6 min}
Now draft the memo. Use your notes from steps 1 to 3, and edit Claude's draft rather than accepting it.

```prompt Recommendation memo
Draft a one-page memo from me to Harrow & Pike's managing partner recommending how to respond to the LexForge proposal. Structure: Recommendation (two sentences); Why (three bullets: currency and citations, ethical walls and client data, cost and model upgrades); What we should do instead (a context layer on commercial models with iManage permissions, a pilot in one practice group, a test set to measure quality); Questions to send LexForge if the firm wants to keep talking (five). Plain, direct language for a lawyer audience.
```

:::notes Your edited recommendation (two sentences). You'll reuse it in Lesson 14.
