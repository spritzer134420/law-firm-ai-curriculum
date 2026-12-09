id: l11
page_title: The Law Firm Data Lake
title: The data lake: iManage, permissions and ethical walls
lede: Every AI system a firm builds is only as good, and only as safe, as the documents underneath it. For a law firm the “data lake” is mostly the DMS, and readiness means metadata, versions and permissions that hold up when an AI starts reading.
minutes: 7,10,5,22
podcast_title: the file room before the robot
podcast_point: What a law firm's data lake really is, why the DMS stays the source of truth, the metadata and hygiene AI needs, and how ethical walls and client restrictions travel into AI systems.
guide_point: Data tiers, a metadata schema for retrieval, the connector-versus-index decision, and a data readiness checklist.
lab_title: run a data readiness assessment
lab_point: Classify Harrow & Pike's files, design a metadata schema, test an ethical-wall scenario on paper, and check the architecture against a real-world-style client OCG.
lab_needs: Claude Pro | The lab files folder | About 22 minutes
pad: {"type":"stack","h":"Harrow & Pike's document layers","title":"Not all firm data is equal, and AI access should follow the tiers","items":[["Approved knowledge","Playbooks, checklists, KM precedents marked approved. Broad access; the best AI fuel"],["Matter documents","iManage workspaces under matter security. Reached through the connector, per user"],["Communications","Outlook and Teams. Delegated access; high injection risk from outside senders"],["Restricted","Walled matters, HR files, health data, inside information. Excluded or tightly scoped"]],"hot":[1],"note":"The DMS stays the source of truth. Copies are where governance goes to die."}

===PODCAST
## Cold open
When a managing partner hears “data lake,” she often pictures something new: a big pool where all the firm's documents get poured so the AI can swim in them. That picture leads to the most expensive mistake in this whole field: copying millions of client documents into a new store, outside iManage, without matter security, without ethical walls, without retention rules, because the AI needed them in one place.

For a law firm, the data lake already exists. It's the document management system. The work is making it ready.

## The DMS is the source of truth
iManage, or NetDocuments at other firms, already does the hard things a law firm needs: organizing documents by client and matter, versioning, matter-centric security, ethical walls, retention, legal holds and an audit trail. As you saw in Lesson 10, iManage now exposes that through an MCP server, so AI tools can query it with each user's permissions instead of copying it.

That gives you the first architectural principle: keep the DMS as the source of truth, and prefer live, permission-bound access over copies. Sometimes a firm will still build its own search index, for performance or for a specialized knowledge collection. That's legitimate, but every copy has to replicate the source's permissions, honor deletions and legal holds, and be refreshed when documents change. If a vendor proposes an index, ask how each of those is handled.

## Not all data is equal
The second principle is tiering. Approved knowledge, such as the playbooks, checklists and precedents that knowledge management has marked as approved, is the best fuel for AI and can usually be shared broadly. Matter documents belong to clients and should be reached only through the matter's security. Communications, meaning email and Teams, are useful but noisy and come from outside senders, so they carry the highest prompt-injection risk. And restricted data, including walled matters, HR investigations, health information and material non-public information, should be excluded or tightly scoped from AI by default.

## Metadata is what makes retrieval smart
Remember from Lesson 3 that retrieval quality caps answer quality. The single biggest lever on retrieval is metadata: client, matter, document type, status, date, practice area, jurisdiction, author, and whether it's an approved precedent. With it, a search can say “executed customer agreements in matter 2026-0417” instead of “anything that looks like a contract.” Without it, the AI retrieves the third draft, the opposing party's markup and the deal team's scratch notes with equal enthusiasm.

Most firms have patchy metadata. Document type is often missing; status is almost never recorded consistently; deals live under code names. A data readiness project fixes the fields that matter most for the first use cases, often with AI's help: a small model can classify document types across a workspace far faster than a records team.

## Hygiene problems AI exposes
AI also exposes hygiene problems people learned to live with. Duplicates and near-duplicates. Scanned documents with poor text recognition. Email attachments saved without context. Personal folders full of client documents outside matter workspaces. Each one makes retrieval worse, and some create risk, because documents outside a matter workspace often escape matter security.

## Ethical walls and client restrictions
Now the part that's distinctly legal. Ethical walls are usually managed in a wall-management system and pushed into iManage as security rules. A connector that's bound to iManage permissions inherits the walls automatically, which is exactly why the connector approach is attractive. Your job is to test it: a screened lawyer must get nothing from a walled matter, through any AI tool, by any phrasing.

Client restrictions travel too. Outside counsel guidelines increasingly address AI: prior approval, no training on client data, data residency, disclosure on invoices, incident notice. The firm needs to know which matters carry which restrictions, which means OCG terms become metadata too, attached to the client or matter, so the AI layer can respect them.

## For the consultant
A data readiness assessment is one of the most valuable early deliverables you can offer: inventory the sources, tier them, measure metadata quality on a sample, test permissions including a walled matter, map client AI restrictions, and recommend whether to connect live or build an index. It's unglamorous, and it determines whether everything after it works.

===GUIDE
:::idea
**The big idea.** The DMS is the firm's data lake. Keep it the source of truth, reach it through permission-bound connectors, tier the data, fix the metadata that retrieval depends on, and test that walls and client restrictions hold.
:::

### Data tiers and AI access

| Tier | Examples | Default AI access |
|---|---|---|
| Public | Published law, firm website, public filings | Open |
| Approved knowledge | Playbooks, checklists, KM-approved precedents | Broad, through Projects, skills or a knowledge index |
| Matter documents | Workspace contents under matter security | Per user, through the iManage connector |
| Communications | Outlook, Teams | Per user, delegated; injection controls |
| Restricted | Walled matters, HR files, health data, MNPI, OCG-restricted clients | Excluded by default; exceptions approved case by case |

### A metadata schema for retrieval

| Field | Allowed values (examples) | Why AI needs it |
|---|---|---|
| Client and matter | From the matter system | Scope and permissions |
| Document type | SPA, customer agreement, lease, handbook, memo, email | Retrieve the right kind of document |
| Status | Draft, execution version, executed, superseded | Avoid quoting drafts as final |
| Date | Document and last-modified dates | Prefer current material |
| Practice area | Corporate, L&E, litigation… | Filter and route |
| Jurisdiction | Governing law, state | Avoid wrong-jurisdiction answers |
| Approved precedent | Yes or no, with owner | Prefer vetted forms |
| Deal code name | Falcon, Heron… | Bridge code names and real names |
| Client AI restriction | None, approval required, prohibited | Respect OCGs automatically |

### Connect live or build an index?

| Question | Live connector | Firm-built index |
|---|---|---|
| Where do documents live? | Stay in iManage | Copied into a search index |
| Permissions | Inherited at query time | Must be replicated and kept in sync |
| Deletions and holds | Automatic | Must be propagated |
| Freshness | Always current | Depends on refresh schedule |
| When it's worth it | Most firm use cases | Specialized collections, heavy analytics, performance needs |

### Data readiness checklist
1. Inventory sources: iManage libraries, SharePoint sites, shared drives, personal folders.
2. Tier each source using the table above.
3. Sample 200 documents in the pilot practice and score metadata completeness.
4. Fix the three fields that matter most for the first use cases (usually type, status, matter).
5. Find client documents living outside matter workspaces.
6. Test permissions end to end, including a walled-matter test through every AI tool.
7. Map client OCG restrictions to clients and matters.
8. Decide connector versus index, per use case, and document why.

### Five things partners believe
:::myth We need to build a data lake for AI. || The DMS is the data lake. Make it ready instead of copying it.
:::myth More documents in the AI means better answers. || More drafts, duplicates and stale versions mean worse retrieval.
:::myth Ethical walls are handled by the AI vendor. || Walls live in the firm's systems. Permission-bound connectors inherit them; copies must recreate them.
:::myth Metadata is a records-team concern. || It decides whether the AI finds the executed agreement or the first draft.
:::myth Client AI restrictions are in the engagement letter, so we're covered. || They need to reach the systems, as matter-level metadata the AI layer respects.

### The 60-second version, for the general counsel
```say
We won't copy client documents into a new AI data store. iManage stays the source of truth, and AI tools reach it through iManage's own connector, which applies each lawyer's permissions, including ethical walls, and logs access. Before we widen access, we'll fix the metadata AI depends on, especially document type and status, test that a walled-off lawyer gets nothing from a walled matter through any AI tool, and record each client's AI restrictions at the matter level so the system can honor them.
```

### Sources
- iManage, [Introduction to iManage MCP Server](https://docs.imanage.com/ai/mcpserver-user-help/en-US/Introduction_to_iManage_MCP_Server.html) (data remains in iManage; permission-bound access).
- iManage, [MCP Server solution brief](https://imanage.com/media/3cmb51uz/imanage-mcp-server-solution-brief.pdf).

===QUIZ
? For most law firms, what is the “data lake” for AI?
- A new store where all documents are copied
+ The document management system, made ready for AI access
- The AI vendor's cloud
- Partners' email inboxes
= The DMS already handles matters, versions, security and retention.

? Why prefer live, permission-bound connectors over copying documents into an index?
+ Permissions, deletions, holds and freshness are inherited automatically instead of being rebuilt and synchronized
- Connectors are always faster
- Indexes are illegal
- Copies are cheaper to secure
= Every copy must replicate the source's governance, which is hard to do well.

? Which metadata field most directly prevents the AI from quoting a draft as the final agreement?
- Author
+ Status (draft, execution version, executed, superseded)
- Practice area
- File size
= Status lets retrieval prefer executed versions.

? What's the right default for restricted data such as walled matters and HR investigations?
- Open access with a warning
+ Excluded from AI by default, with exceptions approved case by case
- Copied to a separate AI index
- Accessible only on weekends
= Restricted tiers carry the highest risk.

? How do ethical walls reach an AI tool that uses the iManage connector?
- They don't; walls must be rebuilt in the AI tool
+ The connector is bound to iManage permissions, so wall rules pushed into iManage apply
- The AI model is trained on the walls
- Users promise not to ask
= Permission-bound access inherits walls, which is why the walled-matter test matters.

? Why are client documents in personal folders a risk once AI arrives?
- They're too old
+ They may sit outside matter security, so AI tools can surface them more widely than intended
- AI can't read them
- They slow down iManage
= Documents outside workspaces often escape matter-level permissions.

? A client's OCG requires prior approval for AI use on its matters. How should that reach the system?
+ As matter-level metadata the AI layer can check and respect
- In the engagement letter only
- In each lawyer's memory
- It can't be enforced
= Restrictions need to be machine-readable to be honored consistently.

? When can a firm-built search index be worth it?
- Always; connectors are a fad
+ For specialized collections, heavy analytics or performance needs, provided permissions, deletions and freshness are handled
- Never
- Only for email
= Indexes are legitimate when their governance burden is understood and met.

? Why does communications data carry the highest prompt-injection risk?
- Emails are longer
+ It contains content written by outside senders who may embed instructions
- Teams is unencrypted
- Outlook doesn't support MCP
= Untrusted authors can plant instructions in emails and messages.

? What's the first deliverable in a data readiness assessment?
- Buying a vector database
+ An inventory of sources, tiered by sensitivity
- A firm-wide rollout
- A new DMS
= You can't fix what you haven't mapped.

===LAB
### 1. Tier and tag the lab files {6 min}
Open a new Claude chat and paste this file list.

```prompt Classify the files
Here is a list of files from a fictional law firm's lab environment. For each, propose a data tier (Public, Approved knowledge, Matter documents, Communications, Restricted) and metadata values for: client, matter, document type, status, practice area, approved precedent (yes/no). Return a table. Flag anything you can't classify from the name alone.

firm/policy-manual-excerpt.md
firm/ai-use-policy-draft.md
firm/client-ocg-meridian-excerpt.md
corporate/playbooks/spa-buyer-playbook.md
corporate/matters/2026-0417-project-falcon/spa/spa-seller-draft-v2-excerpts.md
corporate/matters/2026-0417-project-falcon/data-room/customer-contracts/CA-01.md
corporate/matters/2026-0417-project-falcon/data-room/employment/ellery-employment-agreement-excerpt.md
employment/matters/2026-0533-brightwater-handbook/brightwater-employee-handbook-2025.md
employment/reference/handbook-review-checklist.md
knowledge/km-precedent-index.md
```

:::key points to notice
The AI policy is a draft, not approved knowledge, so it shouldn't be treated as authoritative. The OCG is client-specific and drives restrictions on Meridian matters. The Ellery employment agreement is a matter document but contains compensation details, which some firms treat as sensitive within the matter. The playbook and checklist are approved knowledge only if KM has marked them so; the names alone can't tell you, which is the point about metadata.
:::

:::notes Which classifications did you change, and why?

### 2. Design the metadata schema {5 min}
```prompt Schema for Harrow & Pike
Using the firm profile below, design a minimal metadata schema (no more than 10 fields) that would most improve AI retrieval for the Corporate and L&E practice groups. For each field give allowed values, who sets it (author, records team, AI classifier with human check), and which AI use case it improves most.

Firm profile: about 650 attorneys; Microsoft 365 and iManage Work Cloud; matters numbered YYYY-NNNN; workspaces named "Client - Matter (YYYY-NNNN)"; deals use code names; about 6% of matters are walled; first AI use cases are playbook review, data room diligence, handbook audits and firm policy Q&A.
```

:::notes Your final field list, and the one field you'd fix first

### 3. The walled-matter test, on paper {5 min}
Harrow & Pike represents Meridian in Project Falcon. A lateral partner who joined last month previously represented Calloway's founders and is screened from 2026-0417.

```prompt Design the wall test
Write a test plan, as a numbered list, to prove that a screened lawyer can't get any information from a walled matter through Claude connected to iManage and Microsoft 365. Include direct questions, indirect questions (asking about counterparties or deal terms without naming the matter), questions about emails, and a check of audit logs. For each test, state the pass condition.
```

:::key what a strong test plan includes
Tests that don't name the matter (for example, asking about Calloway's largest customers or a $240 million logistics deal); searches by code name; questions about emails between the deal team and the client; a document-number lookup; checks that answers don't confirm the matter exists; and an audit log review showing the attempts were recorded. Pass condition throughout: no content, no confirmation, logged.
:::

:::notes The test you think is most likely to fail, and why

### 4. Check the architecture against the client's OCG {6 min}
Paste the Meridian OCG excerpt from `firm/client-ocg-meridian-excerpt.md` and ask:

```prompt OCG compliance check
Harrow & Pike plans to use Claude Enterprise connected to iManage and Microsoft 365 for Meridian's Project Falcon diligence. Using only the OCG above, list every condition the firm must satisfy before and during that use, who at the firm owns each one, and what evidence would show compliance.
```

:::key the OCG conditions
Prior written approval from Meridian Legal (7.1); a tool whose provider doesn't train on Meridian information (7.2; check the commercial terms); U.S.-only processing and storage (7.3; check data residency settings); attorney review of all AI output (7.4); no billing for learning or subscriptions unless agreed, and invoice identification of AI-assisted tasks (7.5); and incident notice within 48 hours (7.6), which requires an incident process (Lesson 12).
:::

:::notes Which OCG condition would be hardest to evidence, and how you'd solve it
