from fastapi import (
    APIRouter,
    Depends
)

from app.models.chat import (
    ChatRequest,
    ChatResponse
)

from app.core.dependencies import (
    get_chatbot_service
)

from app.services.chatbot_service import (
    ChatbotService
)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "",
    response_model=ChatResponse
)
async def chat(
    request: ChatRequest,
    chatbot_service: ChatbotService = Depends(
        get_chatbot_service
    )
):

    response = await (
        chatbot_service.process(
            request.question
        )
    )

    return response