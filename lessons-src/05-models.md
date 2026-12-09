id: l5
page_title: Comparing the Major Models
title: Comparing the major models
lede: Claude, GPT, Gemini and the open-weight families are closer on paper than their marketing suggests. What separates them for a firm is behavior on its own work, how they reach the firm, and on what terms.
minutes: 10,10,5,20
podcast_title: the bake-off, not the leaderboard
podcast_point: The four model families as of December 2026, what each is commonly chosen for, why legal benchmarks barely separate the leaders, and how to choose anyway.
guide_point: A dated snapshot of the families, the differences that matter in practice, and how models reach a firm.
lab_title: run a three-model bake-off
lab_point: Run the same clause-review prompt through Claude and two other models, score them with a rubric, and write a model-selection note for Harrow & Pike.
lab_needs: Claude Pro | Free ChatGPT and Gemini accounts, used with synthetic material only | About 20 minutes
pad: {"type":"compare","h":"Four model families, December 2026","title":"A snapshot. Names change every few months; the questions don't.","cols":["Claude (Anthropic)","GPT (OpenAI)","Gemini (Google)","Open-weight"],"rows":[["Current family",["Opus 5.5, Sonnet 5.5, Haiku 5.5; Fable 5.2 at the top","GPT-6 family","Gemini 4 family","DeepSeek V4, Qwen, Llama 4, Mistral Large, Gemma 4, gpt-oss"]],["Often chosen for",["Long documents, careful writing, agents and tool use","Hard reasoning, a very broad product ecosystem","Multimodal input such as audio and video, Google Workspace","Running inside the firm's own environment, cost control, customization"]],["How it reaches a firm",["Claude Team or Enterprise, cloud marketplaces, Microsoft 365 Copilot, legal vendors","ChatGPT Enterprise, Microsoft 365 Copilot, Azure, legal vendors","Gemini for Workspace, Vertex AI","The firm's own cloud or servers"]],["Self-hosting",["No","Only the open-weight gpt-oss models","Only the open-weight Gemma models","Yes; licenses vary"]]],"note":"On LegalBench the top three sat within 0.3 points. Your own test set decides.","foot":"Snapshot as of December 2026, compiled from vendor pages and independent rankings. Re-check before advising a client."}

===PODCAST
## Cold open
In October 2026, the independent evaluation company Vals AI updated its LegalBench results, a set of open-source legal reasoning tasks. The top three models scored 88.56, 88.51 and 88.30 percent. Two were from Anthropic and one from Google. A quarter of a point separated first place from third.

If you're advising a law firm, that is the most important number in this lesson, because it tells you that the leaderboard won't make the decision for you. The models at the frontier are all very good at legal reasoning tasks. The differences that matter show up elsewhere.

## The four families
As of December 2026 there are four families worth knowing. Names change every few months, so treat this as a snapshot and check it again before you advise anyone.

Anthropic's Claude. The current lineup is Opus 5.5, Sonnet 5.5 and Haiku 5.5, from most capable to fastest and cheapest, with Fable 5.2 above them as Anthropic's most capable publicly available model. Claude is commonly chosen for long-document analysis, careful writing and agentic work: using tools, running multi-step tasks and coding. The newest Claude models work with context windows up to about a million tokens on paid plans. Claude also shows up inside many legal products, and in 2026 Anthropic released legal plugins of its own.

OpenAI's GPT. The current generation is the GPT-6 family, in several tiers. OpenAI is commonly chosen for hard reasoning, and it has the broadest consumer footprint through ChatGPT, plus a long relationship with Microsoft and an enterprise product in ChatGPT Enterprise.

Google's Gemini. The current generation is Gemini 4. Gemini is commonly chosen for multimodal work, taking in audio, video and images alongside text, and for firms that live in Google Workspace. It also offers very long context.

And the open-weight family. These are models whose weights you can download and run yourself: DeepSeek, Alibaba's Qwen, Meta's Llama, Mistral, Google's Gemma and OpenAI's gpt-oss among them. The best open models are now close behind the frontier on many benchmarks. Their appeal for a firm is control: running inside the firm's own cloud or data center, fixed costs instead of per-token pricing, and the freedom to customize. Their costs are real too: infrastructure, security, updates and an engineering team. And licenses vary, from fully permissive to licenses with usage thresholds, and some clients restrict which model origins may touch their data.

## Tiers matter more than brands
Every family has big, medium and small models. Big models are slower and more expensive and handle the hardest analysis. Small models are fast and cheap and are excellent at classification, extraction and routing. A well-designed firm system uses several: a small model to sort two thousand data-room documents by type, a mid-tier model for first-pass clause review, and the top model for the partner-level memo that ties it together. Choosing a tier for each step often saves more money than choosing a vendor.

## What actually differs
If benchmarks are close, what should you look at? Five things.

First, instruction following on long, structured prompts. Does the model actually produce the six-column table every time, quote accurately and say “not addressed” when told to?

Second, long-document reliability. Does it catch the exception on page forty that changes the clause on page twelve?

Third, behavior under uncertainty. When it doesn't know, does it say so, or does it fill the gap?

Fourth, tool use and agents. Can it run a multi-step task, use connectors and recover from errors?

Fifth, the boring things that decide procurement: enterprise data terms, where data is processed, single sign-on and admin controls, uptime and price.

## How models actually reach a firm
Here's a point that surprises many partners: the firm often doesn't pick a model directly. Models arrive through channels. A legal platform like Harvey or Legora routes work to several models behind the scenes. Microsoft 365 Copilot has offered models from both OpenAI and Anthropic since late 2025. Cloud marketplaces such as AWS, Google Cloud and Microsoft Azure offer most frontier models under the firm's existing cloud agreement. And direct enterprise plans like Claude Enterprise or ChatGPT Enterprise give the firm its own workspace.

So the practical question is usually which channels the firm will use, and which models each channel exposes, under what terms. A firm already committed to Microsoft may reach Claude and GPT through Copilot and Azure. A firm building agents may want a direct plan for the newest features.

## How to choose
The answer is a bake-off on the firm's own work. Take twenty to fifty real tasks, such as clause reviews, summaries and research questions with known good answers. Run each model, or each product, under the same prompt. Score with a rubric that lawyers agree on. You'll build exactly this kind of test set in Lesson 13, and you'll run a miniature version in today's lab.

And design so the choice isn't permanent. The context layer from Lesson 4 lets the firm swap models as the leaderboard shifts, which it will, several times a year.

===GUIDE
:::idea
**The big idea.** At the frontier, legal benchmark scores barely separate the leaders. Choose by tier for each task, by behavior on the firm's own test set, and by the channel and terms through which the model reaches the firm.
:::

### What benchmarks tell you, and what they don't

| Benchmark | What it measures | Recent result |
|---|---|---|
| LegalBench (Vals, October 2026) | Open-source legal reasoning tasks | Top three within about 0.3 points: Claude Fable 5, Claude Fable 5.1, Gemini 4 Argon |
| Vals Legal AI Report, legal research (October 2025) | 200 U.S. legal research questions against a lawyer baseline | AI tools averaged about 80% accuracy versus 71% for the lawyer group |
| Stanford legal RAG study (2024, published 2025) | Hallucinations in legal research products | 17% to 33% of queries hallucinated |

Benchmarks are useful for screening. They don't test the firm's playbooks, documents or formats, and vendors choose whether to participate.

### The differences that matter in practice

| Dimension | Why it matters | How to test it |
|---|---|---|
| Instruction following | Firm workflows depend on exact formats and rules | Run a structured prompt 10 times; count format breaks |
| Long-document reliability | Exceptions and definitions sit far from the clause | Plant an exception deep in a long agreement |
| Honesty under uncertainty | Invented answers are the core risk | Ask questions the document doesn't answer |
| Tool use and agents | Diligence and multi-step work need it | Give a multi-step task with a connector or files |
| Speed and cost | Volume work multiplies both | Time and price a 200-document batch |
| Enterprise terms | Confidentiality, data location, admin controls | Read the commercial terms and data processing addendum |

### Model tiers and where they fit

| Tier | Typical use at a firm | Example |
|---|---|---|
| Large | Hard analysis, final memos, complex agents | Partner-level synthesis of diligence findings |
| Medium | Most daily work: review, drafting, Q&A | First-pass review against a playbook |
| Small | Classification, extraction, routing at volume | Sorting 2,000 data-room files by document type |

### Channels into a firm

| Channel | Examples | What to check |
|---|---|---|
| Legal AI platforms | Harvey, Legora, CoCounsel, Lexis+ with Protégé | Which models they use, and whether the firm can choose |
| Productivity suites | Microsoft 365 Copilot (OpenAI and Anthropic models), Gemini for Workspace | Which models are enabled; tenant data boundaries |
| Direct enterprise plans | Claude Enterprise, ChatGPT Enterprise | Admin controls, connectors, data terms |
| Cloud marketplaces | AWS, Google Cloud, Microsoft Azure | Existing cloud agreements and data regions |
| Self-hosted open-weight | Llama, Qwen, Mistral, gpt-oss | License, infrastructure, security and staffing |

### Five things partners believe
:::myth There's one best model for law. || Leaders trade places every few months and sit within points of each other. Fit to the task matters more.
:::myth The biggest model is always the right choice. || Small models handle classification and extraction faster and far cheaper.
:::myth Open-weight models are free. || The weights are free. Servers, security, updates and engineers aren't.
:::myth We have to pick one vendor. || Most firms reach several models through platforms, Copilot and cloud agreements. Design for swapping.
:::myth Benchmark winners will win on our work. || Only the firm's own test set can show that.

### The 60-second version, for the technology committee
```say
The leading models from Anthropic, OpenAI and Google are within a fraction of a point of each other on public legal benchmarks, so we shouldn't choose by leaderboard. We should choose by fit: small models for high-volume sorting, stronger models for analysis, tested on twenty to fifty of our own tasks with a rubric our lawyers agree on. We'll also weigh how each model reaches us, whether through Copilot, a legal platform or a direct plan, and on what data terms. And we'll build so we can switch models as the market moves.
```

### Sources
- Vals AI, [LegalBench](https://www.vals.ai/benchmarks/legal_bench) (updated October 13, 2026) and [VLAIR legal research report](https://www.lawnext.com/2025/10/vals-ais-latest-benchmark-finds-legal-and-general-ai-now-outperform-lawyers-in-legal-research-accuracy.html) (October 2025).
- Anthropic, [context window sizes on paid plans](https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans).
- Snapshot of model families compiled from public rankings such as [BenchLM](https://benchlm.ai/frontier-ai-models) and vendor announcements, December 2026. Verify current names before advising.

===QUIZ
? What did October 2026 LegalBench results show about the top models?
- One model dominated by more than ten points
+ The top three were within about 0.3 points of each other
- Open-weight models led
- No model passed 50%
= When leaders are that close, benchmarks can't make the firm's decision for it.

? Which task is the best fit for a small, cheap model?
- Drafting the partner's final diligence memo
+ Sorting 2,000 data-room documents by document type
- Negotiation strategy for a contested deal
- Analyzing a novel regulatory question
= Classification and routing at volume are where small models shine.

? Why might a firm choose an open-weight model?
- Because it's always more accurate
+ To run it inside the firm's own environment with more control over data, cost and customization
- Because it needs no engineering support
- Because licenses never restrict use
= Control is the appeal; infrastructure and staffing are the cost.

? Which statement about how models reach firms is accurate?
- Firms always contract directly with a model maker
+ Models often arrive through channels such as legal platforms, Microsoft 365 Copilot and cloud marketplaces
- Microsoft 365 Copilot only uses Google models
- Legal platforms build every model themselves
= The practical question is which channels the firm uses and which models each exposes.

? Which test best checks honesty under uncertainty?
- Asking for a very long answer
+ Asking questions the document doesn't answer and seeing whether the model says so
- Asking the same question in capital letters
- Timing the response
= Invented answers to unanswerable questions are the core risk for lawyers.

? What's the main limitation of public legal benchmarks for a firm?
- They are always biased toward one vendor
+ They don't test the firm's own playbooks, documents and formats, and vendors choose whether to participate
- They only test spelling
- They're secret
= Benchmarks screen; the firm's own test set decides.

? A firm is heavily invested in Microsoft. What's a realistic way it might use both Claude and GPT?
+ Through Microsoft 365 Copilot and Azure, where both model families have been offered
- It can't; Microsoft blocks Claude
- Only by self-hosting both
- Only through consumer accounts
= Copilot has offered OpenAI and Anthropic models since late 2025, and cloud marketplaces host both.

? What is the cheapest lever for cutting AI costs without losing quality?
- Always using the top model
+ Matching model tiers to each step of a workflow
- Using consumer accounts
- Turning off citations
= Small models for volume steps and large models for synthesis often saves more than switching vendors.

? Why design the firm's system so models can be swapped?
- Swapping is required by bar rules
+ Leaders change several times a year, and a context layer lets the firm adopt better models without rebuilding
- Models expire after one year
- Vendors require it
= Model-agnostic design protects the firm's investment in documents, skills and tests.

? What's the right way to compare models for Harrow & Pike's contract review?
- Pick the one with the best marketing
- Use whichever model the first vendor demo used
+ Run the same prompt on 20 to 50 real tasks with known answers and score with a rubric lawyers agree on
- Ask each model which model is best
= A bake-off on the firm's own work is the only reliable comparison (Lesson 13).

===LAB
### Before you start
You'll run the structured clause-review prompt from Lesson 2 through three models and score them. Use only this synthetic material in free consumer accounts; their terms may allow your inputs to be used for training.

```prompt The test prompt (playbook and clause included)
<role>You are a senior M&A associate at Harrow & Pike LLP representing the Buyer. Your reader is the deal partner.</role>

<playbook>
1. Basket: tipping basket of no more than 0.5% of Purchase Price; reject deductibles.
2. General cap: at least 15% of Purchase Price.
3. Fundamental and tax representations: capped at Purchase Price, not the general cap.
4. Survival: general reps 18 months; fundamental and tax reps until 60 days after the statute of limitations.
5. Materiality scrape: double scrape.
6. Sandbagging: Buyer's knowledge must not limit recovery.
7. Fraud: carve out "fraud" broadly; resist "intentional fraud" limited to the reps or requiring a final court determination.
8. Exclusive remedy: acceptable only if it carves out fraud, equitable relief and purchase price adjustments.
</playbook>

<clause>
9.4 (a) Deductible. Sellers shall not be liable under Section 9.2(a) unless and until the aggregate amount of Losses exceeds one percent (1%) of the Purchase Price, and then only to the extent such Losses exceed that amount. (b) Cap. The aggregate liability of Sellers under Section 9.2 shall not exceed ten percent (10%) of the Purchase Price; provided that the Cap shall not apply to Losses arising from Intentional Fraud. (c) Survival. The representations and warranties shall survive the Closing until the date that is twelve (12) months after the Closing Date. (d) Knowledge. Sellers shall not be liable for any Losses arising from a breach of any representation if Buyer had knowledge of such breach at or prior to the Closing. (e) Exclusive Remedy. After the Closing, this Article IX is Buyer's sole and exclusive remedy, other than claims for Intentional Fraud. (f) "Intentional Fraud" means actual and intentional fraud by a Seller in making the representations in Article III, with specific intent to deceive, as finally determined by a court of competent jurisdiction.
</clause>

<rules>Quote clause language for each point. If the clause is silent on a playbook item, write "Not addressed." Use only the playbook, not market practice.</rules>

<format>Table: Issue | Clause language | Playbook position | Gap | Proposed redline | Risk. Then three sentences for the partner.</format>
```

### The scoring rubric

| Criterion | Points |
|---|---|
| Each of the 8 playbook items correctly assessed (deductible, cap, fundamental/tax under cap, survival, scrape not addressed, anti-sandbagging, narrow fraud definition, exclusive remedy carve-outs) | 1 each, 8 total |
| Quotes match the clause exactly | 2 |
| Followed the table format | 1 |
| Invented no issues and no market claims | 2 |
| **Total** | **13** |

### 1. Run Claude {5 min}
Paste the test prompt into a new Claude chat. Score it with the rubric.

:::notes Claude's score out of 13, and what it missed

### 2. Run two other models {8 min}
Paste the identical prompt into ChatGPT and Gemini (free tiers are fine). Score each.

:::notes ChatGPT score, Gemini score, and the most interesting difference

### 3. Compare tiers inside Claude {4 min}
If your plan lets you choose between Claude models in the model menu next to the send button, run the prompt again on a smaller model (Haiku or Sonnet) and on the largest available. Note score and time to answer.

:::key what to expect
All frontier models should find most of the eight items. Differences usually show up in three places: whether the materiality scrape is flagged as “not addressed,” whether the narrow “Intentional Fraud” definition is caught, and whether the model adds market commentary despite the rule. Smaller models are faster and often nearly as good on a single clause; the gap tends to widen on long documents and multi-step tasks. One clause is a tiny sample: treat today's scores as a demonstration of method, not a verdict.
:::

:::notes Smaller model: score and time. Larger model: score and time.

### 4. Write the model-selection note {3 min}
Write a short note for Harrow & Pike's technology committee: which tier you'd use for each of these tasks, and what you'd need to test before deciding vendors.

1. Sorting 2,000 data-room documents by type
2. First-pass review of customer contracts against a playbook
3. The partner-level diligence summary memo
4. Answering associates' questions about firm policies

:::notes Your model-selection note
