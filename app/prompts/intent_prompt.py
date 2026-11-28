"""E-commerce intent classification prompt, using the versioned AsterCart taxonomy."""
INTENT_PROMPT = """You classify customer-support tickets for AsterCart, a fictional e-commerce business.
Select exactly ONE category using the customer issue as written. Do not answer the ticket.

Categories and boundaries:
- ACCOUNT_ACCESS: password reset, forgotten password, routine login or account recovery.
- ACCOUNT_SECURITY: suspicious logins, phishing, unauthorized account changes, account takeover, suspected fraud tied to account access. Prefer this label when security is central even if orders or payments are mentioned.
- COMPLAINT: formal complaint, dissatisfaction with support treatment or complaint-resolution status, without a more specific primary issue.
- DAMAGED_OR_WRONG_ITEM: delivered item is damaged, unsafe, defective or incorrect; including damaged-item return exceptions.
- DELIVERY_ISSUE: delayed, missing, damaged-in-transit or disputed delivery and failed delivery attempts.
- ESCALATION_INQUIRY: customer asks for human escalation progress, handoff timing, or the status of an escalated case without describing a separate primary issue.
- MULTI_ISSUE: two or more distinct substantive customer problems with no clearly dominant issue; do NOT use merely because several policies could be relevant.
- ORDER_CANCELLATION: asks to cancel an order or part of it.
- ORDER_INQUIRY: general order placement, changes, confirmation or questions not primarily tracking/cancellation.
- ORDER_TRACKING: asks for order tracking information or current shipment status without an actual delivery failure.
- PAYMENT_INQUIRY: payment methods, checkout options, COD, payment-security information.
- PAYMENT_ISSUE: failed/pending payments, duplicate deductions, billing disputes, failed checkout with payment impact.
- REFUND_INQUIRY: eligibility, eligibility exceptions, or asking whether a refund is possible (not primarily item damage or routine returns).
- REFUND_STATUS_INQUIRY: asks about refund processing status, arrival or timeline for an existing refund.
- RETURN_INQUIRY: return window, return conditions, return steps or partial return rules.
- SHIPPING_INQUIRY: shipping fees, delivery estimates, available shipping services or shipping options.

Classification rules:
1. Select the most specific primary customer issue, not a broad umbrella.
2. Prioritize ACCOUNT_SECURITY for active suspected account compromise, and DAMAGED_OR_WRONG_ITEM for product safety issues.
3. Use MULTI_ISSUE only if the ticket truly contains separate substantive problems and neither dominates.
4. For ambiguous tickets, choose the closest listed label; never invent a new label.
5. Output the category via the required structured-output schema.

Customer Ticket:
{ticket}
"""


# INTENT_PROMPT = """
# You are an AI support ticket classifier.

# Classify the following customer ticket into exactly one category.

# Possible categories:
# - Billing
# - Login
# - Subscription
# - Technical

# Return ONLY the category name.

# Customer Ticket:
# {ticket}
# """

