from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    create_engine,
)
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DATABASE_URL = "mysql+pymysql://root:@localhost:3306/godfather_wiki"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


class Family(Base):
    __tablename__ = "families"

    family_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False, unique=True)
    head_of_family = Column(String(100), nullable=False)
    base_city = Column(String(100), nullable=False)

    characters = relationship("Character", back_populates="family")
    businesses = relationship("Business", back_populates="family")


class Character(Base):
    __tablename__ = "characters"
    __table_args__ = (
        CheckConstraint("birth_year >= 1850", name="ck_char_birth_year"),
        Index("idx_character_full_name", "full_name"),
    )

    character_id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(120), nullable=False)
    nickname = Column(String(80), nullable=True)
    role_title = Column(String(100), nullable=False)
    birth_year = Column(Integer, nullable=False)
    alive_or_deceased = Column(String(20), nullable=False, default="Alive")
    family_id = Column(Integer, ForeignKey("families.family_id"), nullable=True)

    family = relationship("Family", back_populates="characters")
    events = relationship("CharacterEvent", back_populates="character")
    quotes = relationship("Quote", back_populates="character")
    vehicles = relationship("Vehicle", back_populates="owner")
    meetings = relationship("MeetingAttendee", back_populates="character")


class Location(Base):
    __tablename__ = "locations"

    location_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    city = Column(String(100), nullable=False)
    state_or_region = Column(String(100), nullable=False)
    location_type = Column(String(60), nullable=False)

    events = relationship("Event", back_populates="location")
    businesses = relationship("Business", back_populates="location")
    meetings = relationship("Meeting", back_populates="location")


class Event(Base):
    __tablename__ = "events"

    event_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(140), nullable=False)
    event_year = Column(Integer, nullable=False)
    description = Column(Text, nullable=True)
    location_id = Column(Integer, ForeignKey("locations.location_id"), nullable=False)

    location = relationship("Location", back_populates="events")
    characters = relationship("CharacterEvent", back_populates="event")
    quotes = relationship("Quote", back_populates="event")


class CharacterEvent(Base):
    __tablename__ = "character_events"

    character_id = Column(Integer, ForeignKey("characters.character_id"), primary_key=True)
    event_id = Column(Integer, ForeignKey("events.event_id"), primary_key=True)
    involvement_type = Column(String(80), nullable=False)

    character = relationship("Character", back_populates="events")
    event = relationship("Event", back_populates="characters")


class Business(Base):
    __tablename__ = "businesses"

    business_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    business_type = Column(String(80), nullable=False)
    is_front_business = Column(Boolean, nullable=False, default=True)
    location_id = Column(Integer, ForeignKey("locations.location_id"), nullable=False)
    family_id = Column(Integer, ForeignKey("families.family_id"), nullable=False)

    location = relationship("Location", back_populates="businesses")
    family = relationship("Family", back_populates="businesses")


class Alliance(Base):
    __tablename__ = "alliances"

    alliance_id = Column(Integer, primary_key=True, autoincrement=True)
    family_a_id = Column(Integer, ForeignKey("families.family_id"), nullable=False)
    family_b_id = Column(Integer, ForeignKey("families.family_id"), nullable=False)
    status = Column(String(60), nullable=False)
    start_year = Column(Integer, nullable=False)


class Quote(Base):
    __tablename__ = "quotes"

    quote_id = Column(Integer, primary_key=True, autoincrement=True)
    quote_text = Column(Text, nullable=False)
    scene_context = Column(String(140), nullable=True)
    character_id = Column(Integer, ForeignKey("characters.character_id"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.event_id"), nullable=True)

    character = relationship("Character", back_populates="quotes")
    event = relationship("Event", back_populates="quotes")


class Vehicle(Base):
    __tablename__ = "vehicles"

    vehicle_id = Column(Integer, primary_key=True, autoincrement=True)
    model = Column(String(100), nullable=False)
    color = Column(String(40), nullable=True)
    year_est = Column(Integer, nullable=True)
    owner_character_id = Column(Integer, ForeignKey("characters.character_id"), nullable=False)

    owner = relationship("Character", back_populates="vehicles")


class Meeting(Base):
    __tablename__ = "meetings"

    meeting_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(140), nullable=False)
    meeting_year = Column(Integer, nullable=False)
    outcome = Column(String(160), nullable=True)
    location_id = Column(Integer, ForeignKey("locations.location_id"), nullable=False)

    location = relationship("Location", back_populates="meetings")
    attendees = relationship("MeetingAttendee", back_populates="meeting")


class MeetingAttendee(Base):
    __tablename__ = "meeting_attendees"

    meeting_id = Column(Integer, ForeignKey("meetings.meeting_id"), primary_key=True)
    character_id = Column(Integer, ForeignKey("characters.character_id"), primary_key=True)
    role_in_meeting = Column(String(100), nullable=False)

    meeting = relationship("Meeting", back_populates="attendees")
    character = relationship("Character", back_populates="meetings")


class Favor(Base):
    __tablename__ = "favors"

    favor_id = Column(Integer, primary_key=True, autoincrement=True)
    description = Column(String(200), nullable=False)
    favor_status = Column(String(40), nullable=False)
    requested_year = Column(Integer, nullable=False)
    requester_character_id = Column(Integer, ForeignKey("characters.character_id"), nullable=False)
    granted_by_character_id = Column(Integer, ForeignKey("characters.character_id"), nullable=False)


def init_db():
    Base.metadata.create_all(engine)