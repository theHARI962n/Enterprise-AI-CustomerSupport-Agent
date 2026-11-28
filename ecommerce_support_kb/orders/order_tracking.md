---
doc_id: OR-002
title: Order Status, Tracking, and Shipment Visibility
version: '1.0'
effective_date: '2026-11-21'
owner: Order Operations
category: orders
applies_to: India storefront; fictional AsterCart operations
---

# Order Status, Tracking, and Shipment Visibility (OR-002)

## Purpose
Explain how AsterCart customers can track orders and interpret fulfillment states. This document defines status semantics; **it cannot provide real tracking results**, which must come from the order-management and carrier systems.

## Canonical order and shipment statuses
- `PAYMENT_PENDING`: payment verification incomplete; does not confirm dispatch.
- `CONFIRMED`: order accepted; not yet necessarily packed.
- `PROCESSING`: fulfillment team preparing the order.
- `PACKED`: parcel assembled, awaiting carrier handoff.
- `SHIPPED`: carrier handoff recorded; a tracking reference may be available.
- `OUT_FOR_DELIVERY`: carrier anticipates delivery in the current route; delivery is not guaranteed that day.
- `DELIVERED`: carrier recorded delivery. If customer disputes receipt, investigate; do not assume resolution from status alone.
- `DELIVERY_EXCEPTION`: carrier reported an issue such as address problem, failed attempt, weather, or operational delay.
- `RETURN_TO_SENDER`: shipment is returning to warehouse; not the same as an approved refund.
- `CANCELLED`: order or line cancelled; inspect line-level status in split orders.

## Split shipments and partial delivery
An order may ship in multiple parcels, each with its own carrier tracking ID and delivery date. An order marked `PARTIALLY_SHIPPED` or `PARTIALLY_DELIVERED` should not be described as fully delivered. Always evaluate the requested item and parcel, not only the order-level label. The return window in RR-001 is measured from the **delivery date of the relevant item**, not from the earliest parcel or initial order date.

## Estimated delivery windows
Displayed delivery estimates are forecasts, not guaranteed delivery dates unless the purchase explicitly includes an approved service guarantee. Carrier scans can lag. An absence of tracking updates does not prove a lost parcel. Support should check the latest scan, handoff time, expected delivery window, and any carrier exception before escalating.

## Tracking and escalation procedure
1. Identify the order and verify authorized access before revealing tracking information.
2. Retrieve the per-parcel tracking records and latest timestamps from approved tools.
3. Clearly distinguish the last recorded event from an inferred location or arrival estimate.
4. If the package is past the estimated window or tracking is inconsistent, open a delivery investigation only through an authorized ticketing integration; never fabricate a ticket number.
5. If carrier says `DELIVERED` but the customer did not receive it, follow missing-delivery verification: check delivery proof and safe-place details through approved systems, then escalate to fulfillment. Do not guarantee a refund or automatically blame the customer.

## Special cases
- “The app shows shipped but tracking link is blank”: tracking activation may lag; verify carrier handoff and tracking record before advising next steps.
- “Only one of two items arrived”: inspect parcel/line mapping; do not say the entire order was delivered.
- “My parcel was marked delivered yesterday, but I never got it”: treat as delivery dispute and trigger investigation workflow.
- “Can I return my item while it is in transit?” A standard post-delivery return is not yet available; cancellation or carrier-intercept options may apply under OR-003.

## Data safety
Carrier details and customer address are personal data. Share them only after authorization. Do not solicit passwords, OTPs, or full card details.

## Related policies
OR-001 (Order Placement), OR-003 (Cancellation), RR-001 (Returns), RR-005 (Wrong/Damaged Goods).
