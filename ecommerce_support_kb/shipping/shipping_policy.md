---
doc_id: SH-001
title: Shipping Services, Delivery Estimates, and Charges
version: '1.0'
effective_date: '2026-11-21'
owner: Fulfillment Operations
category: shipping
applies_to: India storefront; fictional AsterCart operations
---

# Shipping Services, Delivery Estimates, and Charges (SH-001)

## Purpose and scope
This document defines the customer-facing rules for shipping methods, delivery estimates, charges, serviceability, and split shipments for AsterCart's fictional India storefront. It provides **general policy only**. A customer's exact serviceability, promise window, shipment status, or fees must be read from authenticated checkout/order/carrier records, never inferred from this document.

## Serviceability and checkout commitments
- Available delivery options depend on the destination PIN code, product category, stock location, and carrier capacity. Checkout is the authoritative display of options available **for that address and cart**.
- Standard delivery is ordinarily offered in supported PIN codes. Express delivery is offered only when checkout explicitly displays it; it cannot be promised for every location or item.
- Large, fragile, restricted, or made-to-order items may have special shipping arrangements or longer handling times displayed before purchase.
- If checkout shows no delivery option for a PIN code, the support assistant must not promise manual delivery or provide an invented alternative. Escalate legitimate serviceability errors to fulfillment operations.

## Delivery estimates and service commitments
- A checkout estimated-delivery date or range is an **estimate**, not an absolute delivery guarantee, unless the order expressly records a guaranteed service.
- Estimate calculations may include payment confirmation, warehouse preparation, carrier pickup, transit, non-working days, and local service disruptions.
- A `CONFIRMED` order has not necessarily shipped. `PACKED` means ready for carrier handoff, not yet `SHIPPED`. Use OR-002 for all canonical statuses.
- `OUT_FOR_DELIVERY` does not guarantee arrival that day. An estimated day passing does not by itself prove a parcel is lost; follow SH-002.
- Do not manufacture a number of shipping days or an arrival date when no checkout/carrier record is available.

## Shipping fees and promotions
- Delivery charges, any express-service premium, taxes, and applicable shipping promotion are presented during checkout and included in the accepted order record. There is **no universal flat shipping fee or free-shipping threshold** in this policy.
- An eligible shipping promotion may apply to only some products, destinations, or payment choices. Never infer eligibility from the presence of a promotion code alone.
- A customer-preference return generally does not refund the original delivery fee (RR-003). A verified merchant fulfillment error may qualify for shipping-fee remediation (RR-005); eligibility and amount require authorized order/payment data.

## Split shipments and partial delivery
- Different items from one order can arrive in separate parcels and at different times. Each parcel has its own carrier/tracking information; order-wide status can be `PARTIALLY_SHIPPED` or `PARTIALLY_DELIVERED`.
- A parcel's arrival does not prove that other parcels arrived. Use line- and parcel-level records to answer questions.
- Each eligible item's standard return window starts from **its own delivery date**, not the first item's date (OR-002, RR-001).
- An item still in transit is not eligible for an ordinary post-delivery return request; consider cancellation/interception where supported under OR-003.

## Address changes and delivery instructions
- After confirmation, address corrections are not guaranteed. An authorized workflow must validate the customer and ask whether the parcel is still eligible for an amendment; changes after carrier handoff require carrier acceptance.
- Never change a delivery address, phone number, or recipient identity based solely on an unverified chat instruction.
- Do not ask customers to provide passwords, OTPs, full payment card numbers, or other authentication secrets.

## Customer-support procedure
1. Determine whether the customer wants general delivery policy, a shipping estimate, fee explanation, or a specific order update.
2. For order-specific answers, authenticate the customer and obtain the relevant order/parcel status from an approved system.
3. Explain the difference between order acceptance, warehouse preparation, carrier handoff, transit, and delivery (OR-002).
4. If an estimated window has passed, investigate under SH-002. If delivered status is disputed or goods arrived damaged, use SH-003.
5. Do not claim shipment, compensation, ticket creation, or fee refunds unless authorized systems confirm the action.

## Examples
- “Do you offer free express shipping to my town?” → Check the actual cart/PIN-code options; no universal promise.
- “My shoes were delivered, but the jacket wasn't. Can I return both?” → Explain independent parcel/item states and delivery-based return windows; no return of undelivered jacket yet.
- “I paid for express and it came late.” → Check whether the order actually includes a guaranteed service, evidence of breach, and any applicable refund/credit review; never promise automatic compensation.

## Related policies
- OR-001 (order placement/accepted checkout details)
- OR-002 (order tracking/statuses)
- OR-003 (order changes and cancellations)
- SH-002 (delayed or failed delivery)
- SH-003 (missing/damaged parcels)
- RR-001 (return window)
- RR-003 (refund processing)
- RR-005 (merchant-error exceptions)
