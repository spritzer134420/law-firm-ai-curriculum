id: l6
page_title: Legal AI Vendor Landscape
title: The legal AI vendor landscape
lede: Firms aren't choosing one AI tool. They're assembling a portfolio of platforms, research incumbents, point solutions and general AI, connected to the same document store. A consultant's value is knowing which job each piece does.
minutes: 10,10,5,20
podcast_title: a portfolio, not a winner
podcast_point: The four categories of legal AI, how the market moved in 2026, and the evaluation questions that cut through a demo.
guide_point: The market map, a weighted evaluation scorecard, buy-build-layer decisions for Harrow & Pike, and RFP questions.
lab_title: build Harrow & Pike's vendor scorecard
lab_point: Build a weighted scorecard with Claude, research one vendor's real security and data terms with citations, and map the firm's use cases to buy, build or layer.
lab_needs: Claude Pro with web search available | About 20 minutes
pad: {"type":"compare","h":"Four kinds of legal AI","title":"Most large firms now license more than one","cols":["Legal AI platforms","Research incumbents","Point solutions","General AI plus a firm layer"],"rows":[["Examples",["Harvey, Legora","Thomson Reuters CoCounsel, Lexis+ with Protégé, Clio's Vincent","Contract tools in Word, e-discovery platforms, intake tools","Claude, ChatGPT Enterprise, Microsoft 365 Copilot"]],["What you buy",["A legal workspace with workflows across practices","AI grounded in their own case law and secondary sources","One job done very well","A general assistant the firm configures"]],["Knowledge comes from",["Your documents plus public law","Their proprietary research content","The task's own data","Your documents, skills and connectors"]],["Watch for",["Seat cost, overlap with each other","Content lock-in, bundle pricing","Integration sprawl","The firm has to build and govern the layer"]]],"note":"The DMS is becoming the common ground: iManage and NetDocuments now connect to any MCP-capable AI.","foot":"Examples, not endorsements. Market facts checked December 2026."}

===PODCAST
## Cold open
In 2023, the question at most large firms was “Should we buy Harvey?” By 2026 the question had changed to “How many of these should we be paying for, and how do they fit together?” Industry analysts started describing legal AI as a portfolio market: firms licensing Harvey and Legora at the same time, moving seats between practice groups, while also paying for CoCounsel or Lexis+ with Protégé through their research contracts, and rolling out Microsoft 365 Copilot to everyone.

If you're going to advise a firm, you need a map of this market that will still make sense next year, when half the product names have changed.

## Four categories
The durable map has four categories.

First, legal AI platforms. Harvey and Legora are the leading names. They sell a legal workspace: drafting, review, research, workflows across practice areas, and integrations with the firm's document management system. Both grew very fast. Harvey reported a valuation of around eleven billion dollars in early 2026; Legora raised at roughly five and a half billion. Analysts estimated their annual revenue in the hundreds of millions.

Second, the research incumbents. Thomson Reuters, which bought Casetext for six hundred and fifty million dollars and turned it into CoCounsel, and LexisNexis with Lexis+ and its Protégé assistant. Clio joined this group when it completed its acquisition of vLex and its Vincent AI product. Their advantage is content: decades of case law, statutes, citators and secondary sources that general models don't own. When a research answer must be grounded in authoritative, current law, this category has a structural edge.

Third, point solutions: tools that do one job very well. Contract drafting and review inside Word, e-discovery platforms, deposition tools, intake and matter-management add-ons. They're often the best at their task and the hardest to govern in aggregate, because each one brings its own data flows, contracts and training.

Fourth, general AI with a firm-built layer. Claude, ChatGPT Enterprise and Microsoft 365 Copilot, configured by the firm with its own instructions, skills, connectors and documents. This is the category this course teaches you to build in. In 2026 it moved closer to legal work. Anthropic released a legal plugin for Claude in February, with commands for contract review and NDA triage, and in May added a dozen practice-area plugins, including corporate and employment. Legal tech stocks dipped on the February news, because investors wondered whether general AI would take over legal tech. LexisNexis, interestingly, responded by integrating Anthropic's plugins into its own platform.

## The quiet shift: the DMS becomes the hub
The most important change of 2026 might be the least flashy. In May, NetDocuments announced an MCP collaboration with Anthropic, and two days later iManage launched its MCP server, a standard connection that lets any MCP-capable AI, including Claude, ChatGPT, Copilot, Harvey and Legora, reach iManage content with the firm's permissions intact. By September, the iManage Work connector was listed directly in Claude's connector directory.

Why does that matter? Because it means the firm's governed document store becomes the common ground that every AI tool draws from. The firm no longer has to bet everything on one AI vendor to get document access. Choosing tools becomes more like choosing applications on a shared platform. You'll work with these connectors in Lesson 10.

## How to evaluate a vendor
Demos are designed to impress. Your job is to turn a demo into evidence. Seven areas cover most of it.

Security and data terms: is client data used for training, where is it processed and stored, how long is it retained, and what certifications exist. Model strategy: which models are underneath, and can the firm choose. Integration: does it connect to iManage and Microsoft 365, and does it respect matter permissions. Workflow fit: does it do the specific tasks the practice groups need, in their formats. Quality: results on the firm's own test set, not the vendor's showcase. Commercials: seat pricing versus usage, minimums, and what happens at renewal. And adoption: training, support and the vendor's track record with firms of this size.

Weight those areas by what matters to this firm, score each vendor on the same tasks, and write down the evidence. A scorecard turns a partner's impression of a demo into a decision the firm can defend.

## Buy, build or layer
For each use case, there are three answers. Buy, when a vendor has a structural advantage, such as research grounded in proprietary case law. Build, rarely, when the firm's process is truly unique and valuable. And layer, when general AI plus the firm's own skills, documents and connectors can do the job well; that is often the cheapest path for firm-specific workflows like playbook review.

A firm like Harrow & Pike will likely end up with a research incumbent for legal research, one legal platform or a general AI layer for drafting and review, a small number of point solutions, and the iManage MCP server connecting them all. Your job is to make that portfolio deliberate rather than accidental.

===GUIDE
:::idea
**The big idea.** Legal AI has become a portfolio market. Map each use case to the category with a structural advantage, connect everything to the governed DMS, and evaluate vendors on the firm's own tasks with a weighted scorecard.
:::

### The market map

| Category | Examples | Structural advantage | Main risk |
|---|---|---|---|
| Legal AI platforms | Harvey, Legora | Broad legal workflows, fast product development | Overlapping seats; cost at scale |
| Research incumbents | CoCounsel, Lexis+ with Protégé, Vincent (Clio) | Proprietary, current legal content and citators | Content lock-in; bundled pricing |
| Point solutions | Contract tools in Word, e-discovery, intake | Depth in one task | Integration and governance sprawl |
| General AI plus firm layer | Claude, ChatGPT Enterprise, Microsoft 365 Copilot | Flexibility; firm-specific workflows; model choice | The firm owns building and governing the layer |

### 2026 developments worth knowing
- **Valuations and growth.** Harvey reported a valuation around $11 billion (March 2026); Legora raised a Series D at about $5.55 billion. Analysts estimated Harvey's revenue near $400 million by mid-2026.
- **Consolidation.** Clio completed its roughly $1 billion acquisition of vLex in November 2025.
- **General AI moves in.** Anthropic released a legal plugin for Claude in February 2026 and a dozen practice-area plugins in May 2026. LexisNexis integrated Anthropic's plugins into Lexis+ with Protégé.
- **The DMS opens up.** NetDocuments (May 12) and iManage (May 14, 2026) announced MCP access for AI tools; the iManage Work connector joined Claude's directory in September 2026.

### A weighted evaluation scorecard

| Area | Weight for Harrow & Pike | Evidence to demand |
|---|---|---|
| Security and data terms | 25% | No training on firm data; retention; data location; SOC 2 or ISO 27001 reports; subprocessors |
| Integration | 20% | iManage and Microsoft 365 connection; matter permissions enforced at query time |
| Quality on firm tasks | 20% | Scores on the firm's own test set (Lesson 13) |
| Workflow fit | 15% | Corporate and L&E tasks in the firm's formats |
| Model strategy | 5% | Which models; ability to choose; upgrade path |
| Commercials | 10% | Seat versus usage pricing; minimums; renewal and exit terms |
| Adoption and support | 5% | Training, customer success, references at similar firms |

### Buy, build or layer: Harrow & Pike's use cases

| Use case | Likely answer | Why |
|---|---|---|
| Case law and statutory research | Buy (research incumbent) | Proprietary, current content and citators |
| Playbook-based contract review | Layer | Firm-specific playbooks become skills (Lesson 8) |
| Due diligence across a data room | Layer or platform | Agents over iManage, or a platform workflow (Lesson 9) |
| Firm policy Q&A | Layer | Small, firm-specific corpus (Lesson 7) |
| Multistate handbook review | Layer | Firm checklists plus client documents |
| E-discovery review | Buy (point solution) | Scale, defensibility, existing review workflows |
| Email and meeting summaries | Suite (Copilot or connectors) | Lives in Microsoft 365 |
| Novel, firm-unique analytics | Build, rarely | Only if valuable and truly unique |

### RFP questions that separate vendors
1. Is any firm or client data used to train or improve models for anyone, including you?
2. Where is data processed and stored, and for how long? Can the firm set retention?
3. Which models do you use, and can the firm choose or exclude any?
4. How do you connect to iManage, and are matter security and ethical walls enforced at query time?
5. Provide your latest SOC 2 Type II report and list your subprocessors.
6. Will you run your product on our test set before we sign?
7. What audit logs can the firm export?
8. What does pricing look like at 650 lawyers, and at renewal?
9. How do we export our work product and configurations if we leave?
10. Which firms of our size and practice mix can we call?

### Five things partners believe
:::myth We need to pick the winner. || Large firms are running portfolios. Pick by use case and connect everything to the DMS.
:::myth Legal-specific tools are always better than general AI. || They win where they own content. For firm-specific workflows, a configured general AI often matches them at lower cost.
:::myth The demo shows what we'll get. || Demos use curated examples. Require results on the firm's own tasks.
:::myth Security reviews are IT's problem. || Confidentiality is a professional duty. Lawyers must understand the data terms (Lesson 12).
:::myth Once we buy, we're locked in. || Only if you let the vendor own the documents and configurations. Keep both in the firm's systems.

### The 60-second version, for the technology committee
```say
We shouldn't try to pick one AI winner; peer firms are building portfolios. Research should come from a provider that owns authoritative content. Firm-specific workflows, like reviewing against our playbooks, can often be built on a general AI platform with our own skills. And iManage's new MCP server means every tool can draw on our governed documents with permissions intact. Every vendor gets scored on the same weighted criteria and our own test tasks, so decisions rest on evidence rather than demos.
```

### Sources
- Rework, [Best Harvey alternatives in 2026](https://resources.rework.com/tools/ai-agents/best-harvey-alternatives) (valuations, adoption figures, Clio and vLex).
- Sacra, [CoCounsel closing gap with Harvey and Legora](https://sacra.com/chat/h/bced963a-4b03-4ff0-ac2a-2fceed15e228/) (revenue estimates, portfolio buying).
- Activant Capital, [Legal AI: The moat, not the model](https://www.activantcapital.com/research/legal-ai) (June 2026).
- Legal IT Insider, [iManage unveils open protocol](https://legaltechnology.com/imanage-unveils-open-protocol/) (May 2026); iManage, [What's new in iManage MCP Server](https://docs.imanage.com/ai/mcpserver-user-help/en-US/What's_new_in_iManage_MCP_Server.html).
- Bloomberg Government, [Anthropic pushes deeper into legal work](https://news.bgov.com/legal-ops-and-tech/anthropic-pushes-deeper-into-legal-work-with-claude-updates) (May 2026).

===QUIZ
? How have analysts described the legal AI market in 2026?
- Winner-take-all, with one dominant platform
+ A portfolio market, where firms license several tools and move seats between them
- A market in decline
- Limited to research tools
= Many large firms contract with multiple platforms and incumbents at once.

? What is the research incumbents' structural advantage?
- Lower prices
+ Proprietary, current legal content such as case law, statutes and citators
- They don't use AI models
- They're the only ones with Word add-ins
= When answers must rest on authoritative law, owning the content matters.

? Why does the iManage MCP server matter for vendor strategy?
- It replaces iManage with AI
+ Any MCP-capable AI tool can reach governed iManage content with permissions intact, so the firm isn't tied to one AI vendor for document access
- It only works with one vendor's model
- It removes the need for permissions
= The governed DMS becomes the hub that many tools draw from.

? Which use case is the strongest case for “buy” from a research incumbent?
+ Case law research that must cite current, authoritative sources
- Firm policy Q&A
- Playbook-based contract review
- Meeting summaries in Outlook
= Proprietary research content is the incumbent's moat.

? Which use case is usually a good fit for “layer” on general AI?
- E-discovery review of five million emails
+ Reviewing contracts against Harrow & Pike's own playbook
- Shepardizing citations
- Court e-filing
= Firm-specific knowledge packaged as skills and connected to the DMS often does this well and cheaply.

? A vendor demo looks excellent. What's the best next step?
- Sign before the price rises
+ Ask the vendor to run on the firm's own test tasks and score results on the same rubric as other vendors
- Ask the partners which demo they liked
- Request more demos
= Evidence on the firm's own work turns impressions into decisions.

? Which RFP question best tests confidentiality?
- “How many customers do you have?”
+ “Is any firm or client data used to train or improve models for anyone, including you?”
- “Do you have a mobile app?”
- “What's on your roadmap?”
= Training use of client data is the first confidentiality question to settle.

? What did LexisNexis do after Anthropic released legal plugins?
- Sued Anthropic
+ Integrated Anthropic's plugins into Lexis+ with Protégé, grounded in Lexis content
- Stopped using AI
- Sold its research business
= Incumbents are combining general AI capabilities with their content advantage.

? What's the main risk of many point solutions?
- They're always inaccurate
+ Integration and governance sprawl: separate data flows, contracts and training for each tool
- They can't run in Word
- They're illegal
= Each tool may be excellent; the portfolio becomes hard to govern.

? How should Harrow & Pike protect itself from vendor lock-in?
- Avoid all vendors
+ Keep documents and configurations in firm systems, require export terms, and connect tools through the DMS
- Sign the longest possible contract for a discount
- Use only consumer tools
= Ownership of documents, skills and test sets keeps the firm free to switch.

===LAB
### 1. Build the scorecard {5 min}
In a new Claude chat:

```prompt Weighted scorecard
I advise Harrow & Pike LLP, a 650-lawyer firm with corporate and labor and employment practices, on Microsoft 365 and iManage Work. Build a weighted vendor evaluation scorecard for legal AI tools as a table with columns: Area | Weight | What a score of 5 looks like | What a score of 1 looks like | Evidence to request. Use these areas and weights: security and data terms 25%, integration 20%, quality on firm tasks 20%, workflow fit 15%, commercials 10%, model strategy 5%, adoption and support 5%. Be specific to law firm confidentiality obligations.
```

:::notes Paste or summarize the scorecard. Change at least one weight and note why.

### 2. Research one vendor's real terms {7 min}
Pick any legal AI vendor or general AI enterprise plan. Make sure web search is on, then ask:

```prompt Research with citations
Using web search, find the current published security and data-use terms for [VENDOR NAME]'s enterprise legal product. Answer these five scorecard questions, citing the specific page for each answer, and say "Not found in public materials" where you can't find an answer:
1. Is customer data used to train models?
2. Where is data processed and stored?
3. What certifications are published (for example SOC 2 Type II, ISO 27001, ISO 42001)?
4. Does it integrate with iManage, and how are permissions enforced?
5. What retention controls does the customer have?
```

Open at least two of the cited pages and confirm they say what Claude says.

:::key what good research looks like
A good answer links to the vendor's own trust center, security page or terms, not to blogs. Expect several “Not found in public materials” answers; vendors often share details only under NDA, and that gap becomes an RFP question. If any citation doesn't support the claim attached to it, that's a live example of why every AI-assisted finding needs checking before it reaches a client.
:::

:::notes Vendor, five answers, and any citation that didn't hold up

### 3. Map buy, build or layer {5 min}

```prompt Use case mapping
For Harrow & Pike, classify each use case as Buy (name the vendor category), Layer (general AI plus firm skills, documents and connectors), or Build (custom software), with a one-sentence reason and the main risk of that choice:
1. Case law research for L&E litigation
2. Buyer-side stock purchase agreement review against the firm playbook
3. Due diligence across a 2,000-document data room
4. Associates' questions about firm policies
5. Multistate employee handbook audits for clients
6. E-discovery for a wage-and-hour class action
7. Drafting first-draft client alerts on new regulations
8. Summarizing Teams meetings and Outlook threads
```

:::notes Where did you disagree with Claude, and why?

### 4. Write three RFP questions of your own {3 min}
Using the guide's list as a start, write three questions specific to Harrow & Pike that a generic RFP would miss (think: L&E data about employees, ethical walls between corporate clients, partner-level adoption).

:::notes Your three RFP questions
