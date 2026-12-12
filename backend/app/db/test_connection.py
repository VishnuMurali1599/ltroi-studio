import sqlalchemy
from sqlalchemy import text
from app.db.session import engine
import logging
from app.core.logging import setup_logging
from app.schemas.conversation import ConversationCreate, ConversationResponse
# print(engine,type(engine))
# print(sqlalchemy.__version__)

# 1
with engine.connect() as connection:
    result = connection.execute(text("SELECT 1"))
    print(result.scalar())

# 2
setup_logging()

logger = logging.getLogger("LTROI_STUDIO")

logger.info("Application started")
logger.warning("Testing warning")
logger.error("Testing error")


# 3
conversation = ConversationCreate(
    title="Prepare Dove bar complete result sheet from 2024-1 to 2025-12"
)

print(conversation)
print(conversation.model_dump())

conversation = ConversationCreate(
    title=123
)
print(conversation)
print(conversation.model_dump())

# 4
# from_attributes=True

conversation = Conversation(
    id=1,
    title="PW Dove Bar LTROI Analysis"
)

response = ConversationResponse.model_validate(conversation)
print(response)
print(response.model_dump())

