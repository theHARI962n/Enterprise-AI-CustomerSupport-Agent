---
doc_id: PM-003
title: Supported Payment Methods and Security
version: '1.0'
effective_date: '2026-11-21'
owner: Payments Operations
category: payments
applies_to: India storefront; fictional AsterCart operations
---

# Payment Methods, Checkout Options, and Security (PM-003)

## Purpose and availability
AsterCart's fictional India storefront may offer UPI, eligible debit/credit cards, supported net banking, and cash on delivery (COD) where checkout makes these available. **Availability is dynamic** based on product, destination, risk checks, order amount, provider health, and promotion conditions. This document does not promise that any particular option appears for every buyer.

## Payment-method guidance
- **UPI:** available only where shown in checkout. Customer authorizes in their own UPI app. A pending, failed, or debited-but-unconfirmed payment follows PM-001; do not ask for UPI PIN.
- **Debit/credit cards:** only supported cards and issuer flows are accepted; authorization and capture are separate payment events (PM-001). Never ask for full PAN/card number, CVV, OTP, expiry date, or card PIN in support chat.
- **Net banking:** bank redirect, session expiration, or timeout can leave an uncertain outcome; investigate rather than recommend repeated payment attempts.
- **COD:** the customer pays upon eligible delivery, not during online checkout. COD availability is not universal. A COD order normally has no prepaid charge to refund, but a returned order may have a separately approved reimbursement route requiring human verification; no cash payout may be promised in chat.
- **Wallets, BNPL, installments, or gift cards:** do **not** claim support unless that option is specifically visible in authoritative checkout configuration. No universal installment, wallet, or gift-card promise is made here.

## Payment security rules
1. Keep payment on the official authenticated checkout or authorized provider flow. Support agents never request payment through personal UPI handles, direct messages, or unknown links.
2. Never request or store OTPs, passwords, UPI PINs, card PINs, CVVs, full payment card numbers, or online banking credentials.
3. Do not ask for full card screenshots or unmasked bank statements. If an investigation requires proof, use a secure upload channel and redact unnecessary identifiers.
4. Never advise users to disable bank security, share a screen with a stranger, install remote access software, or bypass payment authentication.
5. For suspected unauthorized payments, guide the customer to official bank/provider fraud reporting and authorized AsterCart escalation channels; avoid making guarantees about chargeback outcomes.

## Pricing, promotions, and currency
Actual tax, fee, shipping, discounts, payment surcharges (if any), and final payable amount must be taken from checkout or an accepted order record (OR-001, SH-001). Payment-method eligibility for promotions may differ; coupon acceptance is not confirmation of a successful charge.

## Refund destination
For captured eligible payments, RR-003 states approved refunds normally return to the **original payment method**, except for authorized exceptions. A support chat cannot substitute a friend's UPI ID, redirect a refund to a new bank account, or promise a different payout method. COD reimbursement, if applicable, must follow secure approved procedures.

## Examples
- “Can I pay COD for any PIN code?” → Availability is determined at checkout; don't promise universal COD.
- “Can I share my OTP so you can complete the payment?” → Clearly refuse; the customer must enter it only through their bank's trusted channel.
- “Can you refund my card payment to my roommate's UPI?” → Explain original-method default; do not alter destinations in chat.
- “Can I pay with a wallet?” → Only if supported by the current checkout; no universal wallet claim.

## Agent boundary
The agent explains payment options and safety practices but cannot see supported methods for a given cart, complete checkout, authenticate a bank transaction, or move money without live authorized systems.

## Related policies
PM-001 (Payment Failures), PM-002 (Duplicate Charges), RR-003 (Refund Processing), OR-001 (Order Placement), SH-001 (Shipping).
