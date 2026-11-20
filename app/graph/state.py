from typing import TypedDict, NotRequired

class SupportState(TypedDict):
    ticket: str

    intent: NotRequired[str]

    retrieved_documents: NotRequired[list[dict]]

    knowledge: NotRequired[str]

    response: NotRequired[str]

    review: NotRequired[dict]


# class SupportState(TypedDict):
#     ticket: str

#     intent: NotRequired[str]

#     documents: NotRequired[list[Document]]

#     draft_response: NotRequired[str]

#     review_status: NotRequired[str]

#     review_feedback: NotRequired[str]

#     final_response: NotRequired[str]