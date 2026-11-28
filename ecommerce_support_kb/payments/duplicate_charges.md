---
doc_id: PM-002
title: Duplicate Charges and Payment Reconciliation
version: '1.0'
effective_date: '2026-11-21'
owner: Payments Operations
category: payments
applies_to: India storefront; fictional AsterCart operations
---

# Duplicate Charges and Payment Reconciliation (PM-002)

## Purpose and distinctions
A customer may see two apparent debits from one checkout, two separate order payments, or a payment authorization alongside a capture. **Two bank entries do not establish two settled merchant captures.** The proper resolution depends on payment-event records and order linkage, not the customer's description alone.

## Common duplication patterns
- **Authorization + capture:** one temporary hold and one posted charge can look like two charges. The issuer may subsequently release the hold; no automatic merchant refund should be claimed.
- **Repeated checkout attempts:** a timeout can lead the customer to retry; both attempts may have different PSP transaction IDs, and only one or both may have captured.
- **Duplicate orders:** two distinct order IDs can be intentionally or accidentally created. Confirm whether the customer authorized both before applying cancellation rules (OR-003).
- **Duplicate merchant captures:** if separate captured payments improperly relate to one payable order, payments specialists investigate and approve remediation.
- **Pending bank entries:** pending amounts may disappear or settle differently; a screenshot alone does not prove final payment status.

## Reconciliation workflow
1. Authenticate the reporting customer and locate the relevant order(s) and payment attempt(s) through approved services.
2. Compare order IDs, PSP reference IDs, payment method type, currency, amounts, timestamps, and lifecycle states. Avoid copying raw card/bank secrets into logs.
3. Separate pending authorizations from captured/settled payments. Do not label a hold as a second completed payment.
4. Determine whether the orders were both valid, duplicate submissions, or a single order with two captured payments.
5. If a duplicate capture is verified, submit the case to the authorized payment remediation workflow. No agent-initiated transfer or refund without approval.
6. If the customer reports an unauthorized charge, escalate via secure account/payment dispute handling; never ask them to share OTP or full credentials.
7. Communicate the current **verified** findings and next action without guaranteeing amount, timing, or transaction outcome.

## Refunds, cancellations, and evidence
For duplicate *orders*, use OR-003 to determine cancellation eligibility for each order line. For duplicate *captures*, the payments team may void/reverse or initiate a refund depending on PSP state. The RR-003 typical 5–7 business-day arrival target applies only to **confirmed refund initiation**, not to a complaint or unresolved reconciliation case. Never say that the duplicate charge has been refunded simply because a complaint was logged.

## Evidence and privacy
Support may request a masked payment reference, approximate timestamp, amount, and applicable order ID through an approved authenticated channel. The customer must never send a PIN, password, OTP, UPI PIN, CVV, full card number, or full bank credentials. Sensitive disputes should be routed securely.

## Examples
- “The bank shows two ₹1,299 entries, and I have one order.” → Explain hold vs capture vs separate capture possibilities, investigate with authorized order/PSP records; no guaranteed automatic refund.
- “I clicked Pay twice and received two order numbers.” → Determine whether two actual orders exist and whether cancellation is available; do not cancel one just by assuming duplication.
- “Your agent said my refund was sent, but nothing arrived.” → Look up verified refund state and escalate delays under RR-003, rather than repeating an unverified claim.
- “I see one pending charge and one settled charge.” → The pending entry may be a hold; don't call it a confirmed duplicate payment before reconciliation.

## Agent limitations
The assistant may explain possible causes and investigation steps, but not declare a charge fraudulent or duplicated, report a completed reversal, or promise compensation without verified system evidence and authorization.

## Related policies
PM-001 (Payment Failures), PM-003 (Payment Security), OR-001 (Order Placement), OR-003 (Cancellation), RR-003 (Refund Processing).
