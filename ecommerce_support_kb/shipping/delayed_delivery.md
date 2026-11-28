---
doc_id: SH-002
title: Delayed Deliveries, Failed Attempts, and Courier Investigations
version: '1.0'
effective_date: '2026-11-21'
owner: Delivery Support
category: shipping
applies_to: India storefront; fictional AsterCart operations
---

# Delayed Deliveries, Failed Attempts, and Courier Investigations (SH-002)

## Purpose and applicability
This procedure handles shipments that miss estimated delivery windows, stop updating, experience carrier exceptions, or show failed delivery attempts. It is distinct from a **delivered-but-missing dispute** handled under SH-003. Delivery estimates and shipment statuses have the meanings established in SH-001 and OR-002.

## Classification of delivery problems
- **Estimated window not yet passed:** A lack of a recent scan can be normal; explain the latest verified event and estimate, without claiming parcel loss.
- **Past estimated window:** Investigate current scans, carrier exceptions, and order history. Do not automatically mark as lost, refund, or promise a new arrival date.
- **Tracking not updated:** Scan latency is possible. Check the last trustworthy carrier event and timing; do not fabricate new movement.
- **`DELIVERY_EXCEPTION`:** Investigate the specific exception reason. It may reflect address ambiguity, operational disruption, restricted access, service interruption, or weather; do not blame the customer without evidence.
- **Failed delivery attempt:** Validate the carrier's attempt record and permitted redelivery/pickup options. An attempt scan by itself is not proof of customer refusal.
- **`RETURN_TO_SENDER`:** Confirm the carrier/warehouse state. It does not automatically mean refund approval or settlement; use OR-003/RR-003 for downstream options.

## Investigation workflow
1. Ask whether the issue concerns a specific order or a general delivery estimate. For account-specific cases, verify customer ownership using approved authentication; never request an OTP or password in chat.
2. Look up the order, affected parcel, carrier tracking events, destination PIN-code serviceability, promised/estimated window, and relevant exception notes via authorized systems.
3. Compare the latest actual tracking event with the recorded estimate. For multi-parcel orders, investigate **only the affected parcel** unless other parcels show issues.
4. If still within the estimated window and no exception is reported, describe what is known and advise checking the official tracking channel. Do not claim that the parcel is definitely on time.
5. If overdue, stuck, or exception-marked, request a carrier/fulfillment investigation through an authorized ticket tool. Supply verified events, shipment reference, and problem description. If the tool is unavailable, state that the investigation **has not been opened** and offer an authenticated support channel.
6. Follow up using the case status returned by the support system. Do not invent a ticket ID, callback time, revised arrival date, or reimbursement.
7. If a parcel is confirmed lost or non-deliverable, route to SH-003 and appropriate resolution/finance approval workflows. Never initiate a refund merely because tracking stopped updating.

## Address problems and redelivery
- A customer may request a delivery-instruction correction or rescheduling, but eligibility depends on carrier stage, route, service area, and authentication. The chat assistant must not promise a carrier will accept a change.
- Failed attempt notices should be checked against courier evidence; absent or inconsistent attempt proof may warrant escalation.
- If a parcel is returning to sender, determine whether a replacement, reshipment, cancellation, or refund review is appropriate. An RTS scan alone does not prove money is being returned.

## Compensation and urgency
- A delay does not itself guarantee a refund, free replacement, shipping-fee reimbursement, or store credit. Check any recorded delivery guarantee and obtain authorized approval for remedies.
- Escalate urgently if the shipment involves an item flagged for safety, time-critical handling, or a verified high-impact fulfillment incident under applicable internal procedure; do not invent urgency-based entitlements.

## Examples
- “Tracking hasn't changed for two days; has my parcel been lost?” → State that scan gaps do not prove loss; check verified status and estimated delivery window.
- “It is two days past the estimated date.” → Verify the affected parcel and last scan, initiate an investigation only through an authorized tool, and avoid promising a specific resolution date.
- “The courier says delivery was attempted but I was home.” → Verify attempt evidence and offer investigation/redelivery options if available; avoid blaming the customer.
- “Tracking says return to sender. Is my money coming tomorrow?” → Explain that RTS and refunds are different states; check payment/refund processing separately (RR-003).

## Agent authority boundaries
Knowledge-base retrieval supports **explanations**, not access to actual scans, shipping promises, or ticket outcomes. Never say “I've contacted the courier” or “a refund has started” unless a corresponding authorized operation succeeded and returned verifiable confirmation. Avoid collecting secrets, bank details, or unnecessary personal information.

## Related policies
- SH-001 (shipping services, estimates and charges)
- SH-003 (lost/damaged package claims)
- OR-002 (status semantics, split shipments)
- OR-003 (cancellation/interception)
- RR-003 (refund initiation and posting)
- RR-005 (wrong/damaged-item exceptions)
