---
doc_id: OR-003
title: Order Cancellation and Modification
version: '1.0'
effective_date: '2026-11-21'
owner: Order Operations
category: orders
applies_to: India storefront; fictional AsterCart operations
---

# Order Cancellation and Modification (OR-003)

## Scope
Covers customer-requested cancellation of a full order or selected line, and related attempts to change an order. **Cancellation is different from a return**: cancellation concerns an order before delivery; returns follow RR-001 after delivery. A cancellation request is not proof that fulfillment stopped or money was refunded.

## Status-based rules
- `PAYMENT_PENDING`: first investigate payment/order outcome. Do not assert an order was cancelled when no confirmed record exists.
- `CONFIRMED` or `PROCESSING`: cancellation may be accepted if fulfillment has not reached an irreversible processing step; verify line-level state and execute through an authorized cancellation workflow.
- `PACKED`: cancellation is **not guaranteed**; request operations approval if available.
- `SHIPPED` or `OUT_FOR_DELIVERY`: self-service cancellation is generally unavailable. A carrier intercept may be requested where supported, but success is not guaranteed; otherwise advise delivery/return options.
- `DELIVERED`: do not mark as cancelled. Explain return eligibility under RR-001 and possible exception handling under RR-005.
- `CANCELLED`: check whether cancellation applies to the whole order or only some lines and verify payment consequences separately.

## Partial cancellation
The customer may cancel a single item of a multi-item order if the item has not passed its eligible cancellation stage. Do not cancel all items when only one line is requested. Bundle discounts, shipping fees, coupons, and taxes may need authorized recalculation from actual order data. No model-generated monetary adjustment is final.

## Required cancellation workflow
1. Clarify **intent**: information, request to change an address/variant, request to cancel one item, or request to cancel the full order.
2. Verify customer–order association and selected order line(s) through an authenticated tool.
3. Fetch the current fulfillment stage for each affected line; status can change between checking and action.
4. Explain available options and obtain explicit confirmation where the workflow requires it.
5. Execute or request cancellation only with an authorized tool; check the tool result before reporting success. If unavailable, say cancellation is unconfirmed and escalate.
6. If already paid, distinguish a cancellation approval from subsequent refund initiation and settlement (RR-003).

## Refund consequences
An accepted cancellation of a prepaid order may result in a reversal or refund, depending on payment status and method. Never guarantee an immediate payment reversal. Once a refund is initiated, RR-003 provides the typical 5–7 business-day posting target. Cash-on-delivery orders without a prepaid amount generally do not have a prepaid refund.

## Examples
- Customer says “Cancel just the blue shirt, keep the shoes.” Only evaluate the shirt line; keep the other line unchanged.
- Customer says “My order shipped an hour ago, cancel it right now.” Explain interception is uncertain and needs a verified request; do not promise cancellation.
- Customer says “I already got the parcel; cancel it.” Direct to return rules, not order cancellation.
- Customer asks “Can I cancel if it is still processing?” Explain conditional eligibility without claiming an order-specific outcome.

## Safety, limitations, and escalation
A chatbot cannot cancel orders merely by stating so. If live order tools are not available, it can provide rules and direct the customer to authenticated support channels, but **must not claim an action completed**. Escalate race conditions, contradictory shipment states, and disputed cancellations. Preserve idempotency in any later implementation to avoid duplicate cancellation/refund actions.

## Related policies
OR-001 (Placement), OR-002 (Tracking), RR-001 (Returns), RR-003 (Refund Processing).
