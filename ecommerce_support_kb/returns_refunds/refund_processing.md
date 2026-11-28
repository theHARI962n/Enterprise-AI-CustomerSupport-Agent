---
doc_id: RR-003
title: Refund Processing and Status
version: '1.0'
effective_date: '2026-11-21'
owner: Payments Operations
category: returns_refunds
applies_to: India storefront; approved refunds
---

# Refund Processing and Status (RR-003)

## Key distinction: return, approval, refund
A **return request** starts review; a **return authorization** allows the customer to follow return instructions; **inspection approval** confirms accepted returned goods; **refund initiation** is the payment-system event that sends funds back. These are separate states. A support ticket, authorization, or approval is **not proof of a completed refund**.

## Standard workflow
1. Customer submits the request with order ID and selected items. Identity and eligibility are checked under RR-002.
2. If applicable, an authorized system issues return instructions. Do not tell the customer to mail items to an unverified address.
3. The carrier or return center receives the item. The inspection team verifies the returned product and its condition.
4. Eligible approved refunds are calculated from **actual paid item amounts**, taking applicable discounts, taxes, fees, and partial-return adjustments from official order records. No language model may invent a refund amount.
5. The payments team or authorized payment system initiates the refund to the **original payment method**, except where an approved exception applies.
6. Once initiated, the amount **typically appears within 5–7 business days**, but bank/payment-provider delays may occur. This is a service target, not an absolute guarantee.

## Shipping fees, promotions, and partial refunds
Original shipping fees are generally not refunded for preference-based returns. A confirmed wrong-item/damaged-item fulfillment error may qualify for shipping-related remediation under RR-005. Discounts may reduce the returned amount. Buy-one-get-one and multi-item promotions may require recomputation. The agent must rely on the order/payment system for the final figure.

## Checking status
Status may be `REQUESTED`, `AUTHORIZED`, `IN_TRANSIT`, `RECEIVED`, `UNDER_INSPECTION`, `APPROVED`, `REFUND_INITIATED`, `REFUNDED`, `REJECTED`, or `ESCALATED`. Only quote a specific status after looking it up in the authoritative system. If a customer asks “Where is my refund?”, request appropriate verification and order or return reference, then fetch status; do not assume the refund was initiated.

## Delays and failed refunds
If the authoritative record shows `REFUND_INITIATED` but the 7-business-day target has passed, raise a payments investigation. Never request a full card number, PIN, OTP, or login secret. Do not offer to switch refund destination through chat. A refund failure or bank rejection requires secure manual processing.

## Human-in-the-loop boundary
Creating a ticket does **not** move money. A designated reviewer or authorized payment integration must approve/execute financial actions. The support agent may describe next steps but must not say “your refund has been sent” without verified payment-status evidence.

## Related policies
RR-001, RR-002, RR-004, RR-005.
