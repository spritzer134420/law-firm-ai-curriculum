---
name: hp-contract-diligence
description: First-pass due diligence review of a commercial contract (customer, supplier or lease) for an M&A buyer. Use when reviewing data room contracts for change of control, assignment, termination, exclusivity, most-favored-customer pricing, liability caps, governing law and expiry, and when producing a diligence tracker row or issues list.
---

# Harrow & Pike contract diligence (first pass)

## Steps for each contract
1. Identify counterparty, contract number, effective date, term end, auto-renewal and annual value if stated.
2. Read the assignment section and any definition of change of control. Classify change-of-control impact as exactly one of: Consent required / Counterparty may terminate / Notice only / Anti-assignment only (CoC not addressed) / None.
3. Note termination for convenience (who, notice period), exclusivity or non-compete binding the target, MFN pricing, liability cap and governing law.
4. Assign risk: High for consent or termination rights on change of control; Medium for anti-assignment-only, termination for convenience, exclusivity or MFN; Low for notice-only or expiry within 6 months of expected closing; None otherwise.
5. Quote the operative sentence for every issue and give the section number.

## Output
One CSV row per contract with columns: file, counterparty, annual_value, change_of_control, coc_quote, termination_for_convenience, exclusivity, mfn, governing_law, term_end, auto_renew, risk, notes.

## Rules
- A stock purchase is not an assignment unless the contract says a change of control is deemed an assignment, or the clause reaches transfers "by operation of law" (flag those for governing-law analysis).
- Never infer a right the text doesn't contain. If unsure, write "Check" and say why.
- Compare against the disclosure schedule only when asked, and list every discrepancy.
