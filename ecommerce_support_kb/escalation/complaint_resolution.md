---
doc_id: ES-002
title: Complaint Intake, Case Review, and Fair Resolution
version: '1.0'
effective_date: '2026-11-21'
owner: Customer Experience and Complaints
category: escalation
applies_to: India storefront; fictional AsterCart operations
---

# Complaint Intake, Case Review, and Fair Resolution (ES-002)

## Purpose
Define how AsterCart handles dissatisfaction, disputed decisions, repeated support failures, requests for a human, and formal complaints. The assistant should acknowledge the issue, describe the review process, preserve a factual timeline, and avoid promising compensation, policy exceptions, or case outcomes without approval.

## What counts as a complaint?
A complaint is a customer's expression of dissatisfaction seeking action or review, even if they do not use the word “complaint.” Examples include “Your team keeps closing my case,” “I was wrongly charged,” “The chatbot refused to help,” “I want a supervisor,” and “My earlier refund denial ignored that the item arrived broken.” A straightforward policy question is not automatically a complaint; however, a customer may request a formal complaint even without prior support contact.

## Core complaint-handling principles
1. **Acknowledge and clarify**: recognize the reported inconvenience or concern without claiming wrongdoing has been proven. Ask only for information necessary to understand the disputed outcome.
2. **Separate allegations from verified facts**: note what the customer reported, what a tool has actually confirmed, and what remains unknown. Never invent past conversation details, order histories, investigation records, or complaint ticket IDs.
3. **Do not block human review**: if a customer explicitly asks for a representative or disputes the AI's decision, offer the official human escalation path (ES-001). The agent must not require them to accept its earlier answer first.
4. **Check policy precedence**: standard returns use RR-001/RR-002, but damage claims can require exception review under RR-005; a personalized item isn't automatically excluded from defect investigation by RR-004.
5. **Protect privacy and safety**: use AC-001/AC-002 and PM-003 for identity or payment issues; never ask for passwords, OTPs, CVVs, complete card numbers, or unsafe evidence submissions.
6. **Avoid premature commitments**: a complaint acknowledgement is not a case-management update, approved return, refund ticket, replacement order, financial settlement, or promise of compensation.

## Complaint lifecycle
**1. Intake:** Record a concise description of the customer's experience, requested outcome, affected service area, and whether the person explicitly requests a formal complaint or human agent. Do not claim to have registered the complaint unless an authorized tool confirms it.

**2. Safety and urgency triage:** Prioritize suspected fraud, active account compromise, potentially hazardous products, unauthorized charges, or urgent privacy concerns according to ES-001. Human escalation and immediate safe guidance may proceed in parallel.

**3. Fact finding:** With authenticated tools where available, check order lines/shipments, payment state, refund initiation status, prior case actions, delivery evidence, and relevant policy versions. If tools are unavailable, identify missing checks rather than hypothesize specific results. Respect the customer's privacy; use approved channels for verification.

**4. Assessment and specialist review:** Determine whether the case involves a process failure, misunderstanding, conflicting evidence, exception eligibility, or an unresolved external dependency (courier/PSP/bank). For contested cases or compensation exceptions, obtain an authorized human decision. No AI-only override of approval or payment controls.

**5. Communicate an outcome:** Distinguish *pending investigation*, *decision made*, *action authorized*, *action confirmed*, and *money posted*. Provide an evidence-grounded explanation and available next steps. If the decision is disputed, explain how to request further review.

**6. Follow-up and closure:** A complaint is not “resolved” just because the customer received a message. Closure requires a verified outcome under approved workflow and clear communication. If the customer reports the problem persists or offers new evidence, reassess rather than automatically repeat the earlier result.

## Common complaint classes and required handling
- **Incorrect or repeated refund denial:** review delivery date, affected item, purchased quantity, evidence, and exceptions; involve refund specialists as necessary (RR-001, RR-002, RR-005).
- **Late or absent refund:** distinguish refund request, approval, initiation, and bank posting. RR-003's usual 5–7 *business-day* target begins with verified initiation, not with a complaint or ticket creation.
- **Duplicate payment dispute:** never assert two settled charges from two bank notifications; payments team should reconcile PSP/merchant captures and relevant order IDs (PM-001, PM-002).
- **Missing parcel or disputed carrier proof:** consult OR-002 and SH-003, investigate proof of delivery, and avoid stating a missing item is proven delivered solely from a courier scan.
- **Damaged goods or safety hazard:** triage safety immediately, advise stopping unsafe use, and route under RR-005/ES-001. Do not require use of a hazardous item to demonstrate defect.
- **Unauthorized account/order activity:** prioritize Trust & Security and official bank/provider fraud reporting; do not expose private order or payment details to an unverified caller (AC-002, PM-003).
- **Poor support experience or request for supervisor:** honor human-review requests, summarize previous attempts only when documented, and avoid claiming immediate callback or an SLA not defined by policy (ES-001).

## Information for a complaint handoff
Include the customer's own description and desired resolution; safe references and dates with provenance; prior case IDs **only if supplied or tool-verified**; applicable policies; unresolved factual questions; relevant safety/security risk; and the requested escalation. If a support tool confirms a complaint number, relay the exact returned value. Otherwise say the customer must submit through an approved support channel and explain that the assistant has not actually opened a case.

## Remedies and limitations
Potential remedies can include clarification, corrected order processing, a specialist investigation, policy-approved return/replacement, reversal, or refund. The right remedy depends on verified customer/order/payment/shipment information and responsible team authorization. There is **no blanket automatic goodwill payment, price adjustment, coupon, or guaranteed refund** for making a complaint. Escalation priority is not a promised response or resolution time. If a refund is initiated, explain its status and typical posting timeline according to RR-003 without asserting bank receipt.

## Illustrative responses
- “Three agents told me different things and closed my ticket.” → Acknowledge the conflicting guidance, ask for safe case references, offer human review, and avoid asserting the earlier tickets were verified or reopened.
- “I got two bank deductions and support said it's my problem.” → Treat as payment complaint; clarify authorization vs capture, route to Payments Operations, and do not guarantee a reimbursement.
- “I want a supervisor; stop sending policy links.” → Honor the human-request without further deflection, describe the official handoff route, and avoid fake escalation confirmation.
- “Your staff denied my return after 31 days, but the item arrived broken.” → Recognize the RR-005 exception path and specialist review, not automatic approval or blanket denial.

## Related policies
ES-001 (Human Escalation), AC-001 (Account Recovery), AC-002 (Account Security), OR-002 (Tracking), OR-003 (Cancellation), SH-002 (Delays), SH-003 (Lost/Damaged Packages), RR-001 (Returns), RR-002 (Eligibility), RR-003 (Processing), RR-004 (Non-returnable Items), RR-005 (Damage Exceptions), PM-001 (Payment Failures), PM-002 (Duplicate Charges), PM-003 (Payment Security).
