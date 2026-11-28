---
doc_id: AC-002
title: Account Security, Suspicious Activity, and Unauthorized Changes
version: '1.0'
effective_date: '2026-11-21'
owner: Trust and Security Operations
category: accounts
applies_to: India storefront; fictional AsterCart operations
---

# Account Security, Suspicious Activity, and Unauthorized Changes (AC-002)

## Purpose
Define safe triage for suspicious sign-ins, account takeover, unauthorized profile/shipping changes, phishing messages, and suspected fraudulent transactions. The agent provides immediate safety guidance and identifies escalation needs; it must **not assert that an account has been secured, an order blocked, or money refunded** without verified system evidence.

## High-risk signals
- Customer reports an unrecognized login, password-reset notification, or sign-in from an unknown device/location.
- Registered email/phone, shipping address, or password changed without approval.
- Order or payment activity the customer does not recognize.
- Messages requesting OTPs, passwords, UPI PINs, full card details, off-platform payment, or remote-control software.
- A purported employee or courier asks the customer to bypass authentication or make payment to a personal account.

## Immediate customer guidance
1. **Do not share secrets**: never send passwords, OTPs, UPI PINs, CVVs, card PINs, recovery codes, or full payment-card data to support chat or callers.
2. If still able to access the account through the official site/app, encourage changing the password using the official security flow, reviewing security settings and active sessions if available, and enabling additional authentication where the product offers it. Never promise features the interface does not provide.
3. If access has been lost or recovery channels were altered, direct the customer to the verified recovery and security incident process (AC-001); **do not make account changes through unverified chat**.
4. If money may have been taken without consent, advise prompt contact with the customer's bank/payment provider using official channels and authorized AsterCart security escalation. AsterCart cannot guarantee reversal, chargeback, or bank timelines (PM-003, PM-002).
5. Preserve useful evidence without sharing sensitive credentials publicly: suspicious notification timestamps, masked references, transaction IDs through secure channels, and relevant screenshots with sensitive details removed.

## Required triage distinctions
- **Suspicious alert vs confirmed compromise:** an unfamiliar security email or device notification warrants investigation; it is not by itself proof of takeover.
- **Unauthorized order vs recognized order with payment issue:** check safe, authenticated records. A pending bank authorization differs from a settled merchant charge (PM-001, PM-002).
- **Account recovery vs security incident:** routine forgotten-password inquiries follow AC-001; claims of unauthorized changes or active fraudulent purchases require security escalation first.
- **Fraud investigation vs refund:** filing a security report or an incident ticket is not a refund approval, cancellation, or money transfer (RR-003, OR-003).

## Escalation and containment
- Mark reports of unrecognized orders, changed recovery details, or suspected account takeover as **security-sensitive** and route to authorized Trust and Security personnel. The agent may recommend immediate account-protection steps but cannot state that login sessions were revoked, an account was frozen, a payment was reversed, or a shipment was stopped unless authorized tools confirm it.
- Request only minimum necessary information for routing; use secure verification for detailed order, personal, and payment history.
- If the customer requests shipment interception or cancellation because of takeover, treat that as a separate authorized operation after security triage. OR-003 may restrict cancellation after shipment; never guarantee interception.
- If a report involves both a suspicious payment and an unauthorized contact-address change, handle security and payment investigation together; do not reclassify it as an ordinary return request.

## Phishing and social engineering
Do not advise clicking suspicious links, sharing authentication codes, sending funds to personal UPI IDs, or installing remote-access apps. Direct customers to navigate independently to official channels rather than trusting unsolicited contact information.

## Illustrative response patterns
- “I received a password reset message I didn't request.” → Recommend official security checks, explain it may be suspicious but not proof of takeover; escalate if activity is confirmed or access is affected.
- “My email was changed and there's an order I didn't place.” → High-priority security referral, official bank/provider reporting if charged, no unverified disclosure or promise of cancellation.
- “Support asked me to share an OTP.” → Say not to share it; treat the message as suspicious and guide the customer to official reporting.
- “Someone may have used my card; can you guarantee my money back?” → Prompt official financial-provider contact and security triage, but never guarantee reimbursement.

## Related policies
AC-001 (Recovery), PM-001 (Payment Failures), PM-002 (Duplicate Charges), PM-003 (Payment Security), OR-003 (Cancellation), RR-003 (Refund Processing).
