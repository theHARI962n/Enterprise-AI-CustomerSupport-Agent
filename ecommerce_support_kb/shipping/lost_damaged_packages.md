---
doc_id: SH-003
title: Missing, Lost, Tampered, and Transit-Damaged Packages
version: '1.0'
effective_date: '2026-11-21'
owner: Delivery Claims and Fulfillment
category: shipping
applies_to: India storefront; fictional AsterCart operations
---

# Missing, Lost, Tampered, and Transit-Damaged Packages (SH-003)

## Purpose and boundary
This policy describes investigation and escalation when a parcel is marked delivered but cannot be found, is confirmed lost in transit, arrives visibly tampered with, or contains items damaged during transport. It addresses **package-level logistics claims**. Product defects, wrong-item delivery, and return/refund exceptions additionally follow RR-005. Missing contents can require both a parcel investigation and an item-level fulfillment review.

## Types of claims
1. **Delivered but not received:** Carrier recorded `DELIVERED`, customer disputes possession. Delivery scan is evidence to review, **not conclusive proof** the customer received the item.
2. **Suspected lost in transit:** Tracking is overdue, stalled, or carrier reports an exception. Do not call the parcel confirmed lost without verification by the relevant team/carrier.
3. **Confirmed lost/non-deliverable:** Authorized logistics investigation establishes loss or inability to deliver, allowing an approved resolution decision.
4. **Damaged or tampered packaging:** Outer package is torn, wet, re-taped, unsealed, crushed, or otherwise questionable; items may or may not also be damaged.
5. **Missing items from received parcel:** Compare ordered line items, packing list, parcel weights where available, and fulfillment records; do not assume theft, fraud, or customer fault.

## Investigation and verification workflow
1. Classify the issue and identify the affected parcel and item(s); for a split order, do not treat all shipments as missing.
2. Verify customer authority and retrieve actual order/fulfillment/carrier data via approved tools. Do not request passwords, OTPs, or full payment-card details.
3. For `DELIVERED` disputes, check carrier proof-of-delivery, recorded location, recipient confirmation (if any), relevant safe-place details, and whether there were multiple parcels. Ask the customer to check ordinary safe locations if appropriate, without treating that as a denial requirement.
4. For stalled/overdue transit, begin with SH-002; escalate to a loss claim if carrier evidence supports it. No automatic refund on a stalled scan.
5. For visibly damaged/tampered parcels, collect an order reference and safe, relevant evidence (photos of packaging/item/label when available), while minimizing personal data exposure. Absence of a photo must not trigger automatic rejection; follow approved alternative verification.
6. For missing line items, inspect packing/dispatch evidence, shipment mapping, and any prior claims. Do not promise to ship replacements without authorization.
7. Create or update a claims ticket through an authorized system, recording the issue and available evidence. If no tool exists, clearly state that the claim is not yet filed.
8. A trained specialist determines appropriate remediation: reshipment, repair, replacement, refund review, or denial with documented reason. **The chatbot does not independently release funds or authorize a replacement.**

## Timing guidance and exceptions
Customers are encouraged to report missing/damaged deliveries promptly and to preserve packaging and evidence. There is no invented automatic 24-hour or 48-hour claim cutoff in this policy. For damaged/incorrect items, RR-005 encourages reporting within **7 calendar days of delivery**, but later reports (including after day 30) require review, not automatic rejection. Ordinary change-of-mind returns remain subject to the 30-calendar-day delivery-based window in RR-001.

## Resolution and payment semantics
- A filed claim, favorable investigation, return authorization, refund approval, and `REFUND_INITIATED` are separate milestones. Never conflate them.
- For confirmed fulfillment error, a specialist may approve replacement or refund and consider related shipping-charge remediation under RR-005.
- If a refund is **verified as initiated**, RR-003's typical 5–7 business-day posting target applies; it is not a guarantee and does not begin when a customer merely reports loss.
- For suspected fraud or contradictory delivery evidence, refer the case to authorized review. Do not accuse the customer or disclose internal fraud indicators.

## Safety-sensitive cases
If a broken or damaged product poses an electrical, chemical, sharp-object, or other safety hazard, recommend stopping use and escalate promptly to the appropriate human team. Do not advise risky self-repair or continued use.

## Examples
- “The courier says delivered, but nothing is here.” → Verify delivery evidence and open an authenticated claim/investigation; do not assume successful delivery or instant refund.
- “My parcel tracking has been stuck for five days. Replace it.” → Investigate under SH-002; loss/replacement is not yet established.
- “I received a crushed package; my speaker is broken.” → Collect safe evidence, evaluate item damage under RR-005, and escalate for authorized remediation.
- “The box has only one of the two products, but my order says both shipped.” → Check line-to-parcel mapping and packing records before concluding an item is missing.
- “My personalized gift arrived cracked 35 days ago.” → Exclusion under RR-004 and standard 30-day window do not automatically eliminate RR-005 exception review; do not guarantee outcome.

## Related policies
- SH-001 (shipping and estimates)
- SH-002 (delayed deliveries and investigations)
- OR-002 (statuses, split shipments)
- RR-001 (ordinary returns)
- RR-003 (refund status and timelines)
- RR-004 (non-returnable exclusions)
- RR-005 (damaged, wrong, or defective items)
