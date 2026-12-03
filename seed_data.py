from models import (
    Alliance,
    Business,
    Character,
    CharacterEvent,
    Event,
    Family,
    Favor,
    Location,
    Meeting,
    MeetingAttendee,
    Quote,
    SessionLocal,
    Vehicle,
    init_db,
)


def run_seed():
    init_db()
    db = SessionLocal()

    if db.query(Family).count() > 0:
        print("Seed data already exists.")
        db.close()
        return

    # 1. Families (4 rows)
    corleone = Family(name="Corleone", head_of_family="Vito Corleone", base_city="New York")
    tattaglia = Family(name="Tattaglia", head_of_family="Philip Tattaglia", base_city="New York")
    barzini = Family(name="Barzini", head_of_family="Emilio Barzini", base_city="New York")
    cuneo = Family(name="Cuneo", head_of_family="Carmine Cuneo", base_city="New York")
    db.add_all([corleone, tattaglia, barzini, cuneo])
    db.flush()

    # 2. Characters (6 rows)
    vito = Character(full_name="Vito Corleone", nickname="The Godfather", role_title="Don", birth_year=1891, alive_or_deceased="Deceased", family_id=corleone.family_id)
    michael = Character(full_name="Michael Corleone", nickname=None, role_title="Don / Successor", birth_year=1920, alive_or_deceased="Alive", family_id=corleone.family_id)
    sonny = Character(full_name="Santino Corleone", nickname="Sonny", role_title="Underboss", birth_year=1916, alive_or_deceased="Deceased", family_id=corleone.family_id)
    tom = Character(full_name="Tom Hagen", nickname=None, role_title="Consigliere", birth_year=1910, alive_or_deceased="Alive", family_id=corleone.family_id)
    tattaglia_don = Character(full_name="Philip Tattaglia", nickname=None, role_title="Don", birth_year=1890, alive_or_deceased="Deceased", family_id=tattaglia.family_id)
    barzini_don = Character(full_name="Emilio Barzini", nickname=None, role_title="Don", birth_year=1888, alive_or_deceased="Deceased", family_id=barzini.family_id)
    db.add_all([vito, michael, sonny, tom, tattaglia_don, barzini_don])
    db.flush()

    # 3. Locations (4 rows)
    compound = Location(name="Corleone Compound", city="Long Beach", state_or_region="New York", location_type="Residence")
    louis_rest = Location(name="Louis Restaurant", city="Bronx", state_or_region="New York", location_type="Restaurant")
    sicily_loc = Location(name="Corleone Village", city="Corleone", state_or_region="Sicily", location_type="Town")
    church_loc = Location(name="St. Patrick's Cathedral", city="New York", state_or_region="New York", location_type="Church")
    db.add_all([compound, louis_rest, sicily_loc, church_loc])
    db.flush()

    # 4. Events (4 rows)
    ev1 = Event(title="Connie's Wedding", event_year=1945, description="Family gathering at the Corleone estate.", location_id=compound.location_id)
    ev2 = Event(title="Sollozzo and McCluskey Shooting", event_year=1946, description="Michael shoots Sollozzo and Captain McCluskey.", location_id=louis_rest.location_id)
    ev3 = Event(title="Exile in Sicily", event_year=1947, description="Michael stays in Sicily and marries Apollonia.", location_id=sicily_loc.location_id)
    ev4 = Event(title="Baptism Murders", event_year=1955, description="Coordinated hits on rival heads during baptism.", location_id=church_loc.location_id)
    db.add_all([ev1, ev2, ev3, ev4])
    db.flush()

    # 5. Character_events (5 rows)
    db.add_all([
        CharacterEvent(character_id=vito.character_id, event_id=ev1.event_id, involvement_type="Host"),
        CharacterEvent(character_id=michael.character_id, event_id=ev2.event_id, involvement_type="Shooter"),
        CharacterEvent(character_id=michael.character_id, event_id=ev3.event_id, involvement_type="Exiled"),
        CharacterEvent(character_id=michael.character_id, event_id=ev4.event_id, involvement_type="Mastermind"),
        CharacterEvent(character_id=sonny.character_id, event_id=ev1.event_id, involvement_type="Groomsman"),
    ])

    # 6. Businesses (4 rows)
    db.add_all([
        Business(name="Genco Pura Olive Oil", business_type="Olive Oil Import", is_front_business=True, location_id=compound.location_id, family_id=corleone.family_id),
        Business(name="Tattaglia Brothels", business_type="Nightlife / Vice", is_front_business=False, location_id=louis_rest.location_id, family_id=tattaglia.family_id),
        Business(name="Barzini Gambling Clubs", business_type="Casinos", is_front_business=False, location_id=church_loc.location_id, family_id=barzini.family_id),
        Business(name="Cuneo Bakery Supply", business_type="Food Distribution", is_front_business=True, location_id=compound.location_id, family_id=cuneo.family_id),
    ])

    # 7. Alliances (3 rows)
    db.add_all([
        Alliance(family_a_id=corleone.family_id, family_b_id=cuneo.family_id, status="Truce", start_year=1949),
        Alliance(family_a_id=tattaglia.family_id, family_b_id=barzini.family_id, status="Allied", start_year=1946),
        Alliance(family_a_id=corleone.family_id, family_b_id=tattaglia.family_id, status="Hostile", start_year=1946),
    ])

    # 8. Quotes (4 rows)
    db.add_all([
        Quote(quote_text="I'm gonna make him an offer he can't refuse.", scene_context="Johnny Fontane request", character_id=vito.character_id, event_id=ev1.event_id),
        Quote(quote_text="It's not personal, Sonny. It's strictly business.", scene_context="Before meeting Sollozzo", character_id=michael.character_id, event_id=ev2.event_id),
        Quote(quote_text="Keep your friends close, but your enemies closer.", scene_context="Advice on strategy", character_id=vito.character_id, event_id=ev1.event_id),
        Quote(quote_text="Leave the gun. Take the cannoli.", scene_context="After Paulie Gatto hit", character_id=sonny.character_id, event_id=ev2.event_id),
    ])

    # 9. Vehicles (3 rows)
    db.add_all([
        Vehicle(model="Cadillac Series 62", color="Black", year_est=1941, owner_character_id=vito.character_id),
        Vehicle(model="Lincoln Continental", color="Dark Blue", year_est=1948, owner_character_id=sonny.character_id),
        Vehicle(model="Alfa Romeo Spider", color="Red", year_est=1947, owner_character_id=michael.character_id),
    ])

    # 10. Meetings (3 rows)
    m1 = Meeting(title="Five Families Peace Summit", meeting_year=1946, outcome="Narcotics compromise discussed", location_id=compound.location_id)
    m2 = Meeting(title="Corleone Family War Council", meeting_year=1947, outcome="Move HQ to Nevada planned", location_id=compound.location_id)
    m3 = Meeting(title="Caporegime Final Briefing", meeting_year=1955, outcome="Final hits ordered", location_id=church_loc.location_id)
    db.add_all([m1, m2, m3])
    db.flush()

    # 11. Meeting_attendees (4 rows)
    db.add_all([
        MeetingAttendee(meeting_id=m1.meeting_id, character_id=vito.character_id, role_in_meeting="Speaker"),
        MeetingAttendee(meeting_id=m1.meeting_id, character_id=tattaglia_don.character_id, role_in_meeting="Opponent"),
        MeetingAttendee(meeting_id=m2.meeting_id, character_id=tom.character_id, role_in_meeting="Advisor"),
        MeetingAttendee(meeting_id=m3.meeting_id, character_id=michael.character_id, role_in_meeting="Leader"),
    ])

    # 12. Favors (3 rows)
    db.add_all([
        Favor(description="Help Johnny Fontane get a movie role", favor_status="Granted", requested_year=1945, requester_character_id=sonny.character_id, granted_by_character_id=vito.character_id),
        Favor(description="Arrange safe passage to Sicily", favor_status="Granted", requested_year=1946, requester_character_id=michael.character_id, granted_by_character_id=vito.character_id),
        Favor(description="Settle dispute over bakery route", favor_status="Pending", requested_year=1950, requester_character_id=tom.character_id, granted_by_character_id=michael.character_id),
    ])

    db.commit()
    db.close()
    print("Seed data inserted successfully into all 12 tables.")


if __name__ == "__main__":
    run_seed()