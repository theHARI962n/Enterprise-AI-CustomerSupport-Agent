---
doc_id: ES-001
title: Human Escalation, Priority, and Authorized Handoffs
version: '1.0'
effective_date: '2026-11-21'
owner: Customer Experience Operations
category: escalation
applies_to: India storefront; fictional AsterCart operations
---

# Human Escalation, Priority, and Authorized Handoffs (ES-001)

## Purpose and scope
This policy defines when an AsterCart AI support assistant must refer a case to an authorized human team, how to prioritize the referral, what information a safe handoff includes, and what the assistant must *not* claim. It applies to orders, shipments, returns, refunds, payments, accounts, and complaints. **An escalation recommendation is not a created ticket, investigation, approval, cancellation, or refund.** Confirm successful routing only after an authorized tool returns an acknowledged case identifier or equivalent verified result.

## AI support authority and boundaries
- The current knowledge-base-only assistant can explain policies, ask clarifying questions, summarize next steps, and recommend a verified support channel. It cannot read a live order, payment, courier, or account record solely from Markdown documents.
- An integrated agent may open or update cases **only if** an authorized tool is present, the caller has passed required authentication, and the tool confirms success. Otherwise explain how the customer can initiate a handoff using the official site/app or approved support workflow.
- Never invent a ticket number, escalation status, SLA, callback arrangement, staff name, investigation result, payment outcome, or an action that has not occurred. Avoid promising immediate responses or exact closure dates.
- Request minimum necessary information. Never collect passwords, OTPs, UPI PINs, CVVs, full card details, or bank credentials in chat. Personal records and transaction status require secure identity verification (AC-001, AC-002, PM-003).

## Priority tiers and routing
**P0 — Immediate safety or active security risk.** Examples: overheating electrical item, exposed wiring, suspected account takeover with active unauthorized orders, phishing requests for OTPs, ongoing unauthorized transactions. Tell the customer to stop using a potentially dangerous product; for suspected fraud, advise prompt official bank/provider reporting and account-security steps. Route safety concerns to Product Safety/Trust & Security and active compromise to Trust & Security. The assistant must not declare the threat resolved.

**P1 — High urgency, material unresolved harm.** Examples: confirmed repeated captured charges awaiting payments investigation; disputed `DELIVERED` scan for a high-value parcel; verified shipment discrepancy for essential goods; an unaddressed failed refund after the normal posting target; repeated case failures involving money or access. Route to Payments, Fulfillment, or a specialist customer-support team as appropriate, without making financial guarantees.

**P2 — Standard specialist review.** Examples: damaged-item exception beyond the 30-day return window; policy conflicts; uncertain warranty/return classification; requests involving a non-returnable item and delivery defects; multiple failed delivery attempts requiring carrier investigation; complaint not resolved by documented self-service steps. Route to the responsible specialist after collecting appropriate safe context.

**P3 — Information and routine assistance.** Examples: general payment-method availability, estimated shipping options, standard return-process guidance. Resolve with published information where possible; offer the approved support channel if the customer needs account-specific action.

Priority indicates **triage order, not guaranteed response time, eligibility, compensation, or refund approval**. Escalate to a higher tier when newly disclosed facts justify it; do not downgrade active account compromise to an ordinary cancellation inquiry.

## Mandatory escalation triggers
1. Potential product safety hazard, dangerous damage, fraud, account takeover, credential harvesting, or threats to customer data (AC-002, SH-003, RR-005).
2. Order-specific or financial decisions require unavailable authenticated records or authorized tools; an AI answer alone cannot complete those decisions (OR-003, RR-002, RR-003, PM-001, PM-002).
3. Conflicting policies or evidence; non-returnable items with verified or claimed defects; exception requests after the standard return window (RR-004, RR-005).
4. Disputed delivery, missing package, partial shipment, uncertain courier evidence, or repeated unsuccessful logistics attempts requiring investigation (OR-002, SH-002, SH-003).
5. Customer asks for a person, disputes an earlier agent decision, reports repeated failed resolutions, or requests a formal complaint (ES-002).
6. The reviewer flags unsupported claims, privacy violations, or unverified action claims that the assistant cannot safely correct without a human decision.

## Handoff preparation and safe minimal summary
A safe handoff should include, where available and permitted: (a) **customer's stated issue and desired outcome**, (b) affected order/item/parcel/payment reference in masked or secure form, (c) relevant dates as *reported by the customer* with explicit source attribution, (d) observed risk flags and priority rationale, (e) relevant policy IDs, (f) actions **actually confirmed** by tool responses, (g) outstanding verification/evidence needs, and (h) the responsible team. Do not attach an unverified payment number as a confirmed capture or represent customer statements as authoritative system facts.

Use neutral, traceable language such as: “You reported two card entries after checkout failed; we cannot determine from this chat whether both were captured. Payments review is needed to reconcile the payment references (PM-001, PM-002).”

## Suggested team routing
- Trust & Security: compromised accounts, phishing, unauthorized changes (AC-002).
- Payments Operations: captured-payment reconciliation, duplicate-charge disputes, refund status discrepancies (PM-001, PM-002, RR-003).
- Fulfillment/Carrier Investigations: disputed deliveries, lost packages, failed delivery attempts (OR-002, SH-002, SH-003).
- Returns & Refunds Specialists: exception eligibility, non-returnable categories, damaged/incorrect items (RR-002, RR-004, RR-005).
- Customer Experience/Complaint Resolution: unresolved complaints, repeated mishandling, formal escalation requests (ES-002).

## Status communication and follow-up
If an authenticated case-management tool confirms case creation, quote only the returned identifier/status and explain that review is pending. If no tool exists or the tool fails, **do not say a case has been opened**; instead provide the verified support route and what the customer can prepare. Do not guarantee a remedy before responsible teams review evidence. For a initiated refund, RR-003 gives a **typical** posting target of 5–7 business days, not a promise and not a timeline starting on escalation.

## Worked scenarios
- “My personalized lamp has exposed wiring after 40 days.” → P0 safety advice, specialist review under RR-005 despite RR-004 and the expired ordinary window; no automatic refund.
- “Courier says DELIVERED but nothing arrived.” → Investigate proof of delivery through approved tools; escalate to Fulfillment, not automatic refund or blaming customer (SH-003).
- “Your bot denied my refund, and I want a human.” → Honor human handoff request, document contested rationale and verify policy/record facts; do not repeat the denial as final (ES-002).
- “I received an unfamiliar account email and a payment I don't recognize.” → Prioritize security and bank/provider fraud reporting; payment investigation in parallel (AC-002, PM-003).
- “Can you open a ticket and promise a refund today?” → Clarify that case creation requires authorized tools; refund approval and initiation are separate decisions (RR-003).

## Related policies
ES-002 (Complaint Resolution), AC-001 (Account Recovery), AC-002 (Account Security), OR-002 (Order Tracking), OR-003 (Cancellation), SH-002 (Delayed Delivery), SH-003 (Lost/Damaged Packages), RR-002 (Eligibility), RR-003 (Refund Processing), RR-004 (Non-returnable Items), RR-005 (Damaged Item Exceptions), PM-001 (Payment Failures), PM-002 (Duplicate Charges), PM-003 (Payment Security).
