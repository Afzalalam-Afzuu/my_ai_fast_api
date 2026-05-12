from sqlalchemy import (
    Column, String, Integer, Date, DateTime, Numeric, Text,Float,
    ForeignKey, SmallInteger,Enum,Boolean,DECIMAL,CheckConstraint,BigInteger,DECIMAL
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.sql import func
import uuid
import enum
from sqlalchemy.orm import foreign

from sqlalchemy import text

from app.database.db import Base

# Base = declarative_base()


TENANT_SCHEMA = "public"  # Active Schema
# TENANT_SCHEMA = "dev"   # Inactive Schema


# ----------------------- Topic Model ----------------------- #
class Notice(Base):
    __tablename__ = "notices"
    __table_args__ = {'schema': TENANT_SCHEMA}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    notice_name = Column(String(100), nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    deleted = Column(Integer, nullable=False, server_default=text("0"))


class Topic(Base):
    __tablename__ = "topics"
    __table_args__ = {'schema': TENANT_SCHEMA}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    topic_name = Column(String(100), nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    deleted = Column(Integer, nullable=False, server_default=text("0"))


# ----------------------- SubTopic Model ----------------------- #
class SubTopic(Base):
    __tablename__ = "subtopics"
    __table_args__ = {'schema': TENANT_SCHEMA}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    topic_id = Column(
        ForeignKey(f"{TENANT_SCHEMA}.topics.id"),
        nullable=False
    )
    # topic_id = Column(ForeignKey("topics.id"), nullable=False)
    # topic_id = Column(Integer, nullable=False)
    subtopic_name = Column(String(100), nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    deleted = Column(Integer, nullable=False, server_default=text("0"))

    topic = relationship("Topic", backref="subtopics")


# ----------------------- Instruction Model ----------------------- #
class Instruction(Base):
    __tablename__ = "instructions"
    __table_args__ = {'schema': TENANT_SCHEMA}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    instruction_name = Column(String(100), nullable=False)
    instruction_summary = Column(Text, nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    deleted = Column(Integer, nullable=False, server_default=text("0"))


# ----------------------- Question Model ----------------------- #
class Question(Base):
    __tablename__ = "questions"
    __table_args__ = {'schema': TENANT_SCHEMA}

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    class_id = Column(UUID(as_uuid=True), nullable=False)
    subject_id = Column(UUID(as_uuid=True), nullable=False)
    topic_id = Column(UUID(as_uuid=True), nullable=False)
    subtopic_id = Column(UUID(as_uuid=True), nullable=True)
    question_type_id = Column(UUID(as_uuid=True), nullable=False)
    question_level_id = Column(UUID(as_uuid=True), nullable=False)
    question_title = Column(String(200), nullable=False)
    question_text = Column(Text, nullable=False)
    option_1 = Column(Text, nullable=False)
    option_2 = Column(Text, nullable=False)
    option_3 = Column(Text, nullable=False)
    option_4 = Column(Text, nullable=False)
    right_answer = Column(Text, nullable=False)
    marks = Column(Integer, nullable=False)
    passage_id = Column(UUID(as_uuid=True), nullable=True)
    explanation = Column(Text, nullable=True)
    question_source = Column(String(100), nullable=False)
    educational_prompts_id = Column(UUID(as_uuid=True), nullable=False)
    status = Column(Integer, nullable=False)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    deleted = Column(Integer, nullable=False, server_default=text("0"))


# ----------------------- Role Model ----------------------- #
class Role(Base):
    __tablename__ = "roles"
    __table_args__ = {'schema': TENANT_SCHEMA}


    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    role_name = Column(String(100), nullable=False, unique=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())