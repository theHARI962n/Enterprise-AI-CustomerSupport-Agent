"""Versioned AsterCart ticket taxonomy for the first e-commerce baseline."""
from enum import Enum
from pydantic import BaseModel, Field


class IntentLabel(str, Enum):
    ACCOUNT_ACCESS = "ACCOUNT_ACCESS"
    ACCOUNT_SECURITY = "ACCOUNT_SECURITY"
    COMPLAINT = "COMPLAINT"
    DAMAGED_OR_WRONG_ITEM = "DAMAGED_OR_WRONG_ITEM"
    DELIVERY_ISSUE = "DELIVERY_ISSUE"
    ESCALATION_INQUIRY = "ESCALATION_INQUIRY"
    MULTI_ISSUE = "MULTI_ISSUE"
    ORDER_CANCELLATION = "ORDER_CANCELLATION"
    ORDER_INQUIRY = "ORDER_INQUIRY"
    ORDER_TRACKING = "ORDER_TRACKING"
    PAYMENT_INQUIRY = "PAYMENT_INQUIRY"
    PAYMENT_ISSUE = "PAYMENT_ISSUE"
    REFUND_INQUIRY = "REFUND_INQUIRY"
    REFUND_STATUS_INQUIRY = "REFUND_STATUS_INQUIRY"
    RETURN_INQUIRY = "RETURN_INQUIRY"
    SHIPPING_INQUIRY = "SHIPPING_INQUIRY"


class IntentOutput(BaseModel):
    # A str-valued Enum validates that the output is one of the defined labels.
    intent: IntentLabel = Field(description="One AsterCart e-commerce ticket intent label")


# # output schema for intent classification

# from pydantic import BaseModel, Field

# class IntentOutput(BaseModel):
#     intent: str = Field(
#         description="Support ticket category"
#     )