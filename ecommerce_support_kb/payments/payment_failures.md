---
doc_id: PM-001
title: Failed, Pending, and Interrupted Payments
version: '1.0'
effective_date: '2026-11-21'
owner: Payments Operations
category: payments
applies_to: India storefront; fictional AsterCart operations
---

# Failed, Pending, and Interrupted Payments (PM-001)

## Purpose and authority
This policy covers unsuccessful, timed-out, pending, and interrupted checkout payments. AsterCart payment records and payment service provider (PSP) records are authoritative for transaction state; the chat agent has **no live visibility** from this document alone. Never infer whether a specific customer was charged from a screenshot or a generic policy description.

## Payment lifecycle and terminology
- `INITIATED`: a payment attempt exists; no successful debit or order confirmation is implied.
- `AUTHORISED`: issuer has approved or reserved funds. This is not necessarily a final capture or settlement.
- `CAPTURED`: merchant/PSP has recorded capture of the payment. Check order association separately.
- `PENDING`: final outcome not known or reconciliation in progress; not proof of success or failure.
- `FAILED`: payment processing has failed according to the authorized PSP; check whether an issuer hold or temporary debit is still visible.
- `VOIDED` / `REVERSED`: a previous authorization or transaction is cancelled or reversed; this is distinct from a refund after capture.
- `SETTLED`: interbank/merchant settlement has completed; not a proxy for a delivered product.
- `REFUND_INITIATED`: money is being sent back after an approved refund event; consult RR-003 for posting expectations.

Statuses from issuer, PSP, and order service can temporarily disagree. A bank app showing a debit is not sufficient evidence that AsterCart captured the payment.

## Common scenarios
1. **Checkout page crashes / times out**: customer may have an order, pending transaction, failed payment, or captured funds without a linked order. Check authenticated order history and payment ledger before recommending a retry.
2. **UPI reports debit while checkout reports failure**: retrieve the transaction reference and provider state through authorized systems; do not guarantee reversal or an immediate refund. If unresolved, route to payments reconciliation.
3. **Card shows temporary hold**: authorization can appear as a debit/hold and may later be released by the issuing bank. Do not promise a fixed release time without a provider-specific confirmed SLA.
4. **Order remains `PAYMENT_PENDING`**: do not equate this with `CONFIRMED`, `CANCELLED`, or `PAYMENT_FAILED` (OR-001). Fulfillment should depend on authoritative order state.
5. **Cash-on-delivery order**: no upfront online capture is expected; confirm order placement through OR-001, not by looking for a prepaid transaction.

## Support investigation workflow
1. Determine whether the question is general or refers to a particular transaction.
2. For a particular transaction, use approved authentication; gather only an order reference or masked transaction reference through approved channels. Do not request PIN, CVV, OTP, full card number, UPI PIN, or bank login credentials.
3. Look up the order record, attempt ID, PSP status, capture/void/reversal events, amount, and timestamps using authorized tools (when available).
4. Check for another payment attempt or duplicate order before recommending a retry; follow PM-002 if multiple charges are suspected.
5. If transaction and order states disagree or a pending debit cannot be reconciled, request payments-team review and provide a case reference **only if a real ticket service confirms creation**.
6. Report status with uncertainty and next steps; do not fabricate provider timings, case IDs, or reversal completion.

## Distinguish reversal from refund
A failed or voided attempt may resolve via issuer/provider release or reversal, whereas an already captured and subsequently approved return/cancellation may require a refund. The typical 5–7 **business day** posting expectation from RR-003 starts only after a verified refund is initiated; it does not apply automatically to any failed attempt or temporary authorization hold.

## Example questions and correct guidance
- “I was debited but checkout said unsuccessful. Should I retry?” → First verify the transaction and order; warn about potential duplicate payments and avoid promising instant reversal.
- “My bank shows pending. Is my package shipping?” → Payment pending does not prove an order is confirmed or shipped. Consult OR-001 and OR-002.
- “The payment failed; refund me today.” → Investigate whether funds were captured or merely authorized before identifying the correct reversal/refund path.

## Boundaries and escalations
Knowledge documents do not prove account-specific outcomes. The assistant cannot mark transactions successful, cancel a PSP charge, release funds, issue a payment dispute, or create a ticket without authorized and confirmed tool execution. Escalate discrepancies, unauthorized transaction allegations, and payment-provider reconciliation failures to trained staff.

## Related policies
PM-002 (Duplicate Charges), PM-003 (Payment Methods & Security), OR-001 (Order Placement), OR-003 (Cancellation), RR-003 (Refund Processing).
