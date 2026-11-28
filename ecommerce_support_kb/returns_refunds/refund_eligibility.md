---
doc_id: RR-002
title: Refund Eligibility Decision Rules
version: '1.0'
effective_date: '2026-11-21'
owner: Customer Operations
category: returns_refunds
applies_to: India storefront; refund-related support
---

# Refund Eligibility Decision Rules (RR-002)

## Purpose
Determine whether AsterCart can **provisionally authorize a return/refund request**, not whether money has already been paid. This fictional policy is for project testing.

## Required verification
A final order-specific decision requires verified customer–order association, an item and quantity present in the actual order, delivery date and item status, relevant category exclusions, return reason, and any prior refund/return activity. The assistant must fetch order records through authorized tools when available. A statement such as “I bought it last week” is not proof of purchase. If those records are unavailable, do not guess; request the missing information or escalate.

## Decision sequence
1. **Determine customer intention.** Distinguish “What is the policy?”, “Am I eligible?”, “How much would I receive?”, and “Please initiate a return.” An informational question must not trigger a refund ticket.
2. **Verify account and order.** Never authorize a return for an unverified customer, unknown order, or item not belonging to the order.
3. **Check request date against delivery date.** Standard items are in-window through 30 calendar days after delivery under RR-001. Requests after day 30 are normally ineligible, but consider RR-005 exceptions before rejecting.
4. **Check exclusions and item condition.** Apply RR-004 (e.g., personalized items, activated digital goods, opened hygiene-sealed products) and RR-005 exceptions.
5. **Check prior actions.** A previously fully refunded item cannot be refunded again. Partial returns must only cover requested units that remain eligible.
6. **Choose outcome.** `ELIGIBLE_FOR_RETURN_REVIEW`, `INELIGIBLE`, or `NEEDS_HUMAN_REVIEW` (or `INSUFFICIENT_INFORMATION` if required facts cannot be verified). These are internal evaluation labels, not promises to customers.

## Examples and exceptions
- Eligible standard product delivered 10 days ago, item unused and verified: eligible for return review, subject to inspection.
- Standard product delivered 35 days ago with no special circumstances: ordinarily ineligible; explain the delivery-based window.
- Product delivered 35 days ago and allegedly arrived damaged: **do not automatically reject**; follow RR-005 for evidence and human review.
- Customer purchased headphones and a keyboard but requests only the keyboard returned: evaluate only the keyboard.
- Customer asks what the refund would be: an estimate can be given only using authorized order prices/discounts and eligibility rules, without initiating a refund.

## Safety and authority boundaries
Support agents may explain policies, gather facts, and (when tools are implemented and authorized) create an approval ticket. They cannot guarantee approval, claim that funds have been sent, override category exclusions, invent order information, or independently transfer money. Where a policy conflicts with recorded transaction facts, escalate rather than fabricate a resolution.

## Related policies
RR-001, RR-003, RR-004, RR-005.
