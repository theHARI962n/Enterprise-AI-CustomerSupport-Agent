---
doc_id: OR-001
title: Order Placement, Checkout, and Confirmation
version: '1.0'
effective_date: '2026-11-21'
owner: Order Operations
category: orders
applies_to: India storefront; fictional AsterCart operations
---

# Order Placement, Checkout, and Confirmation (OR-001)

## Scope and purpose
This fictional AsterCart policy covers orders placed through the India storefront. It describes the difference between a cart, submitted checkout, payment result, and confirmed order. It does **not** establish whether any particular customer has an order; live facts come only from the approved order and payment systems.

## Checkout sequence
1. The customer chooses products, quantities, delivery address, and any eligible promotion. Displayed stock and delivery estimates are provisional until the transaction is accepted.
2. Checkout displays a final order review: product variants, quantity, discounted item totals, delivery fees, taxes, and estimated delivery window where available. The amount charged should be confirmed using the payment system.
3. A successful order submission receives an order identifier only after the order service persists the order. A cart ID, checkout session, or payment attempt ID is **not** a confirmed order ID.
4. Orders may enter `PAYMENT_PENDING`, `CONFIRMED`, or `PAYMENT_FAILED`. For payment-on-delivery orders, a confirmed order may have no prepaid charge. A payment authorization alone is not evidence of a completed order.
5. A confirmation notification may be sent by email or within the account. Missing email does not prove there is no order: verify through the authenticated account and order system.

## Order confirmation and duplicate submissions
- If checkout times out or shows an error, do **not** instruct the customer to pay again immediately. First check order status and payment history, including duplicate attempts, through authorized systems.
- If a customer reports a charge but cannot find an order, refer to the payments investigation procedure (planned PM-002) and avoid claiming the money is lost, captured, or refunded.
- An identical-looking pair of orders may represent duplicate submissions or two intentional purchases. Never cancel either without verifying order ownership and obtaining the appropriate request.

## Inventory and substitutions
An order line may later be marked unavailable during fulfillment. AsterCart does not substitute a different item, color, or size without recorded customer approval. Depending on the state, support may request cancellation of the affected line or specialist review. Never promise stock or delivery dates based only on this policy.

## Address and item changes
Once an order is confirmed, address, quantity, or variant changes are **not guaranteed**. If it has not been packed, authorized operations may be able to amend it; after carrier handoff, address changes require carrier approval or an alternate process. Check `OR-003` for cancellation rules and `OR-002` for shipment states. Agents must not edit customer addresses from free-text chat alone; use authenticated workflows.

## Examples
- Customer says “My card was charged, but the site crashed.” Check authoritative payment and order status before proposing another attempt; don't assume an order exists.
- Customer says “I never received the confirmation email.” Ask them to check the authenticated order-history screen; verify the record, not the email alone.
- Customer accidentally ordered the wrong size five minutes ago. Check fulfillment status and authorized modification options; no unconditional promise of changes.

## Agent boundaries
For general checkout questions, answer from this policy without looking up customer records. For a particular order, request order ID/account verification and consult authorized systems. Never expose another customer's order, ask for OTP/card PIN/full card number, or claim a status without a verified record.

## Related policies
OR-002 (Tracking), OR-003 (Cancellation), RR-001 (Returns), RR-003 (Refund Processing).
