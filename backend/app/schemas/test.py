from app.schemas.conversation import ConversationCreate , MessageCreate, MessageResponse, ConversationResponse


message = MessageCreate(
    content="Prepare LTROI analysis",
    role ="user"
)
print(message.model_dump())


message2 = MessageCreate(
    content="Prepare LTROI analysis",
    role="admin"
#message2=message.model_dump()
)
print(message2.model_dump())