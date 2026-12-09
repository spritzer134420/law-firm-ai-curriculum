id: l12
page_title: AI Ethics Security Governance
title: Ethics, security and governance
lede: The professional rules didn't change when AI arrived; they started applying in new places. A firm's AI governance turns ABA Formal Opinion 512, client guidelines and security standards into policies lawyers can actually follow.
minutes: 8,10,5,22
podcast_title: the old rules in new places
podcast_point: What ABA Formal Opinion 512 requires, where confidentiality really bites, what to check in vendor terms, and the governance structure a 650-lawyer firm needs.
guide_point: Opinion 512 rule by rule, vendor due-diligence items, a use-case risk tiering model and the components of a firm AI program.
lab_title: fix Harrow & Pike's draft AI policy
lab_point: Gap-analyze the firm's draft policy against Opinion 512 and a client OCG, rewrite it, tier the firm's use cases by risk, and write an incident playbook.
lab_needs: Claude Pro | The lab files folder (firm folder) | About 22 minutes
pad: {"type":"compare","h":"ABA Formal Opinion 512 in one page","title":"Six duties, and what each means for a firm's AI program","cols":["What it requires","Model Rules","What the firm builds"],"rows":[["Competence",["Know enough about the tool's capabilities and limits","1.1","Training by role; tested workflows"]],["Confidentiality",["Protect client information; informed consent before using self-learning tools with it","1.6, 1.9(c), 1.18(b)","Approved tools list; vendor diligence; consent process"]],["Communication",["Tell clients when AI use affects the representation or they ask","1.4","Client disclosure language; OCG tracking"]],["Candor and merit",["Verify outputs before relying on them in filings","3.1, 3.3, 8.4(c)","Citation checking; review sign-off"]],["Supervision",["Policies and training for lawyers and staff; vendor oversight","5.1, 5.3","AI policy; committee; audit"]],["Fees",["Reasonable fees; no billing for learning the tool","1.5","Billing guidance; AFA pricing"]]],"note":"No new rules. Old rules, new places."}

===PODCAST
## Cold open
On July 29, 2024, the American Bar Association's ethics committee issued Formal Opinion 512, its first comprehensive opinion on lawyers' use of generative AI. Its central move was modest and important: it didn't create new rules. It took the Model Rules lawyers already follow and showed where each one applies when AI is in the workflow.

If you're advising a firm, Opinion 512 is your organizing framework, supplemented by the state bars that have issued their own guidance, including California, Florida, New York City, New Jersey, Pennsylvania and the District of Columbia, among others.

## Competence
The opinion's longest section is about competence under Rule 1.1. Lawyers need a reasonable understanding of the capabilities and limitations of the AI tools they use. Not expertise, but enough to know that models can hallucinate, that outputs vary, and that tools differ. That's a training obligation for the firm, and it's ongoing, because the tools change. The opinion also gives a practical picture of verification: a lawyer can gain confidence in a tool by testing it on a smaller set of documents and checking the results by hand. That's Lesson 13, in ethics language.

## Confidentiality
Confidentiality is where the stakes are highest. Under Rule 1.6, lawyers must protect all information relating to the representation. The opinion says that before lawyers put client information into a self-learning tool, one that may use inputs to train or improve itself, they generally need the client's informed consent, and that boilerplate in an engagement letter isn't enough.

This is where vendor terms become ethics. Read the terms, not the marketing. Under Anthropic's commercial terms, for example, the company says it doesn't train models on data from its commercial products, like Claude Team, Enterprise and the API, unless the customer opts into a development partner program. Consumer plans work differently: individual users choose whether their chats may be used for training, and the retention period depends on that choice. That difference is exactly why personal accounts must never touch client information, whatever names are removed, and why the firm's approved tools run under commercial agreements.

## Communication, candor and supervision
Under Rule 1.4, lawyers must communicate with clients about the means of representation in some situations: when the client asks, when an outside counsel guideline requires it, or when AI output significantly influences a decision; the opinion's example involves using AI to inform jury selection advice. Clients increasingly address this themselves. Many outside counsel guidelines now require approval before AI use, ban training on client data, restrict where data is processed and require disclosure on invoices.

Candor to the tribunal and meritorious claims come next, under Rules 3.1 and 3.3. Every citation and factual assertion in a filing must be verified. Courts have made the consequences concrete, as Lesson 1 showed, and some courts require disclosure of AI use in filings.

And supervision, under Rules 5.1 and 5.3. Managerial lawyers must have measures giving reasonable assurance that lawyers and staff comply, which means policy, training and oversight of vendors as nonlawyer assistants.

## Fees
The fees discussion under Rule 1.5 has real business consequences. Lawyers can't bill clients for time spent learning a tool. If AI makes a task faster, hourly billing must reflect the time actually spent. General tool costs are usually overhead unless the client agrees otherwise. This is one reason firms are rethinking pricing toward fixed fees for AI-assisted work, which Lesson 14 picks up.

## Security standards
On the security side, a firm should expect vendors to show independent assurance: a SOC 2 Type II report, ISO 27001 certification and increasingly ISO/IEC 42001, the management-system standard for AI. Many firms also map their program to the NIST AI Risk Management Framework. And they should ask the practical questions: where data is processed and stored, retention, subprocessors, encryption, single sign-on, audit logs and incident notification.

## What a governance program looks like
Put together, a 650-lawyer firm needs an AI committee with the managing partner, general counsel, CIO, knowledge management and practice leaders; a written policy; an approved tools list with an owner; a process for approving new tools and new use cases; risk tiers for use cases; role-based training; a client-restrictions register fed from OCGs; billing guidance; an incident response process; and a regular review cycle. Harrow & Pike has a committee and a draft policy. In today's lab you'll find out how far that draft is from what Opinion 512 requires.

===GUIDE
:::idea
**The big idea.** Opinion 512 applies existing duties to AI: competence, confidentiality, communication, candor, supervision and fees. Governance is how a firm turns those duties into tools, policies, training and checks that work at the scale of hundreds of lawyers.
:::

### Opinion 512, duty by duty

| Duty (Model Rules) | What the opinion says | Firm control |
|---|---|---|
| Competence (1.1) | Reasonable understanding of capabilities and limits; independent verification | Training by role; tested workflows; test sets |
| Confidentiality (1.6, 1.9(c), 1.18(b)) | Assess disclosure risk; informed consent before using client information in self-learning tools; boilerplate insufficient | Approved tools under commercial terms; vendor diligence; consent process |
| Communication (1.4) | Disclose when the client asks, when OCGs require, or when AI significantly influences decisions | Disclosure language; OCG register |
| Meritorious claims and candor (3.1, 3.3, 8.4(c)) | Verify outputs before relying on them | Citation checking; partner sign-off for filings |
| Supervision (5.1, 5.3) | Measures ensuring lawyers, staff and vendors comply | Policy; training; vendor oversight; audit |
| Fees (1.5) | Reasonable fees; no billing for learning; actual time for hourly work | Billing guidance; AFA strategy |

### Vendor due diligence: what to verify

| Item | What good looks like |
|---|---|
| Training on firm data | Contractually prohibited, unless the firm opts in |
| Retention | Defined, short, configurable by the firm |
| Data location | Region controls meeting client OCGs (for example, U.S.-only) |
| Assurance | SOC 2 Type II, ISO 27001; ISO/IEC 42001 increasingly expected |
| Subprocessors | Listed, with notice of changes |
| Access controls | SSO, role-based access, admin controls for connectors and skills |
| Audit logs | Exportable logs of use and connector access |
| Incident notice | Contractual timeline that lets the firm meet client OCG deadlines |

### Use-case risk tiers

| Tier | Examples | Controls |
|---|---|---|
| Green | Firm policy Q&A, summarizing public law, drafting internal emails | Approved tools; normal review |
| Yellow | Contract review, diligence first pass, handbook audits, research memos | Approved tools; skills and tests; lawyer review of every finding relied on |
| Red | Court filings, client advice relying on AI analysis, anything on restricted data | Citation verification; partner sign-off; client consent where required; logging |
| Prohibited | Client information in personal accounts; unapproved tools; autonomous sending to clients | Blocked technically where possible; training |

### Components of a firm AI program
1. AI committee with a named executive owner.
2. Policy: scope, approved tools, data rules, verification, billing, disclosure, incidents.
3. Approved tools list with an owner and review dates.
4. Intake process for new tools and new use cases.
5. Client-restrictions register from OCGs and engagement terms.
6. Training by role, refreshed when tools change.
7. Quality program: test sets and monitoring (Lesson 13).
8. Incident response: detection, containment, client notice, lessons learned.
9. Annual review of the whole program.

### Five things partners believe
:::myth Removing client names makes personal AI accounts safe. || Facts can identify a matter without names, and consumer terms may permit training. Opinion 512's confidentiality analysis still applies.
:::myth A line in the engagement letter covers consent. || The opinion says boilerplate isn't enough for informed consent.
:::myth If AI saves time, we can still bill the old hours. || Hourly billing must reflect time actually spent.
:::myth The vendor's security page is enough diligence. || Ask for the reports, the contract terms and the subprocessor list.
:::myth Governance slows adoption. || Clear rules let lawyers use approved tools confidently. Ambiguity slows adoption more.

### The 60-second version, for the executive committee
```say
The ABA's Opinion 512 applies our existing duties to AI: competence, confidentiality, communication with clients, candor to courts, supervision and reasonable fees. In practice that means approved tools under commercial terms that prohibit training on our data, informed client consent where required, verification of everything that goes into a filing, training by role, and billing that reflects the time we actually spend. Our draft policy needs work in each of those areas, and we also need a register of client AI restrictions and an incident process.
```

### Sources
- ABA Standing Committee on Ethics and Professional Responsibility, [Formal Opinion 512](https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf) (July 29, 2024); summaries from [Business Law Today](https://www.americanbar.org/groups/business_law/resources/business-law-today/2024-october/aba-ethics-opinion-generative-ai-offers-useful-framework/) and [LawSites](https://www.lawnext.com/2024/07/in-first-ethics-ruling-on-gen-ai-aba-says-lawyers-must-have-reasonable-understanding-of-the-technology-but-need-not-become-experts.html).
- Anthropic, [Commercial Terms of Service](https://www.anthropic.com/legal/commercial-terms), [data use for commercial products](https://support.claude.com/en/articles/9267385) and [updates to consumer terms](https://www.anthropic.com/news/updates-to-our-consumer-terms).
- NIST, [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework); ISO/IEC 42001 (AI management systems).

===QUIZ
? What was the central approach of ABA Formal Opinion 512?
- It created new AI-specific Model Rules
+ It applied the existing Model Rules to lawyers' use of generative AI
- It banned AI in litigation
- It only addressed billing
= The duties are familiar; the opinion shows where they apply.

? What does Opinion 512 say about informed consent and self-learning tools?
+ Lawyers generally need informed consent before putting client information into tools that may use it to train or improve, and boilerplate isn't enough
- Consent is never needed
- Consent is only needed for litigation clients
- A line in the engagement letter is sufficient
= Informed consent must actually inform.

? Under the fees analysis, which billing practice is improper?
- Charging a flat fee for an AI-assisted review
+ Billing the client for time spent learning to use an AI tool
- Billing actual time spent reviewing AI output
- Treating general tool costs as overhead
= Learning time isn't billable; hourly bills reflect time actually spent.

? Why must personal consumer AI accounts never be used with client information, even with names removed?
- They're slower
+ Facts can identify matters without names, and consumer terms may allow training and longer retention, unlike the firm's commercial agreements
- They don't support Projects
- Courts can subpoena them more easily
= Confidentiality analysis turns on the terms and the information, not just names.

? Which security credential is specifically about managing AI systems?
- SOC 1
- PCI DSS
+ ISO/IEC 42001
- HIPAA
= ISO/IEC 42001 is the AI management-system standard; SOC 2 and ISO 27001 cover broader security.

? Which use case belongs in the red tier?
- Firm policy Q&A
+ A brief citing cases found with AI assistance
- Summarizing a public statute for internal training
- Drafting an internal meeting agenda
= Filings trigger candor duties: verify every citation, with partner sign-off.

? What does Rule 5.3 supervision mean for AI vendors?
+ Managerial lawyers need measures to ensure nonlawyer assistance, including vendors' tools, is compatible with the lawyers' obligations
- Vendors must be supervised by a judge
- Vendors are exempt
- Only IT supervises vendors
= Vendor diligence and oversight are part of supervision.

? When does Rule 1.4 call for telling a client about AI use?
- Never
+ When the client asks, when guidelines require it, or when AI output significantly influences a decision in the representation
- Only after a mistake
- Every time any software is used
= Communication obligations depend on context; OCGs often settle it.

? What's the most important thing to verify in a vendor's terms for confidentiality?
- The logo
+ Whether customer data may be used for training, and the retention and location terms
- The number of customers
- Their AI roadmap
= Training use, retention and location drive the confidentiality analysis.

? Which belongs in every firm AI program?
- A ban on all AI tools
+ An incident response process that can meet client notice deadlines
- Unlimited personal account use
- A single annual email reminder
= Clients like Meridian require notice within 48 hours; the firm needs a process.

===LAB
### Before you start
Open `lab-files/harrow-pike/firm/ai-use-policy-draft.md`, `firm/policy-manual-excerpt.md` and `firm/client-ocg-meridian-excerpt.md`. You'll paste them into Claude.

### 1. Gap analysis {6 min}
In a new chat, paste all three documents, then:

```prompt Gap analysis against Opinion 512
Act as outside ethics counsel to Harrow & Pike. Compare the DRAFT AI policy above against (1) the duties in ABA Formal Opinion 512: competence, confidentiality and informed consent, communication, candor and verification, supervision, and fees; (2) the firm's existing Policy P-7; and (3) the Meridian OCG. Return a table: Draft section | Problem | Duty or source | Severity (High, Medium, Low) | Fix. Then list topics the draft doesn't cover at all.
```

:::key the gaps a strong answer finds
Section 3 lets personal accounts be used if client names are removed, which contradicts P-7 and ignores confidentiality and consumer terms (High). Section 4 doesn't address informed consent or client restrictions (High). Section 5 has no verification requirement for citations or filings (High). Section 6 ignores the fees guidance: no rule against billing learning time, no guidance on efficiency and hourly billing (High). Section 7 makes training optional (Medium). Missing entirely: ownership and approval process for tools and use cases, OCG compliance register, client communication, supervision of staff and vendors, incident response with client notice, risk tiers, review cadence, approval signature and effective date.
:::

:::notes The three gaps you consider most serious

### 2. Rewrite the policy {7 min}
```prompt Rewrite
Rewrite the policy as version 1.0 for AI Committee approval. Keep it under two pages, in plain language lawyers will read. Include: purpose and scope; roles (AI Committee, policy owner, KM, IT); approved tools and the approval process for new tools and use cases; data rules by tier, with personal accounts prohibited for any client information; client consent and OCG compliance; verification and citation checking, with partner sign-off for filings; billing; training requirements by role; incident reporting within 24 hours internally so client deadlines can be met; review cadence. Use numbered sections.
```

Edit the result: you're the advisor, not the typist.

:::notes One change you made to Claude's draft, and why

### 3. Tier the use cases {4 min}
```prompt Risk tiers
Assign each Harrow & Pike use case to Green, Yellow, Red or Prohibited, with the required controls in one line each: (1) policy Q&A assistant; (2) buyer-side SPA review against playbook; (3) first-pass data room diligence; (4) multistate handbook audit; (5) a motion citing cases found with AI; (6) summarizing a client's emails using a personal ChatGPT account; (7) drafting a client alert from public sources; (8) an agent that emails diligence findings directly to the client.
```

:::key the tiers
(1) Green. (2), (3), (4) Yellow: approved tools, tested skills, lawyer review of every finding relied on. (5) Red: verify every citation, partner sign-off, check court disclosure rules. (6) Prohibited. (7) Green or Yellow depending on review; it's client-facing, so a lawyer reviews it. (8) Prohibited as described: nothing goes to a client without lawyer review.
:::

:::notes Any tier you'd argue about with a partner

### 4. Write the incident playbook {5 min}
Use the Lesson 10 scenario: an associate reports that Claude, connected to Outlook, followed hidden instructions in a vendor email and pasted a Meridian document into a draft reply, which wasn't sent.

```prompt Incident playbook
Write a one-page incident playbook for this event at Harrow & Pike: immediate containment steps, who is notified internally and when, how to determine whether client information left the firm, Meridian's 48-hour notice requirement under its OCG, what to record, and the follow-up control changes. Use a numbered timeline (first hour, first day, first week).
```

:::notes Who owns the decision to notify Meridian, and by when
