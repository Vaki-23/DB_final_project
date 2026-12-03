from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from models import Character, SessionLocal, init_db


def create_character(db):
    full_name = input("Character full name: ").strip()
    nickname = input("Nickname (or leave blank): ").strip() or None
    role_title = input("Role / title: ").strip()
    birth_year = int(input("Birth year (e.g. 1922): ").strip())
    alive_or_deceased = input("Alive or Deceased (default Alive): ").strip() or "Alive"
    family_id_raw = input("Family ID (or leave blank): ").strip()
    family_id = int(family_id_raw) if family_id_raw else None

    char = Character(
        full_name=full_name,
        nickname=nickname,
        role_title=role_title,
        birth_year=birth_year,
        alive_or_deceased=alive_or_deceased,
        family_id=family_id,
    )
    try:
        db.add(char)
        db.commit()
        print(f"Inserted character with ID={char.character_id}")
    except IntegrityError as e:
        db.rollback()
        print("Constraint error:", e.orig)


def multi_join_report(db):
    sql = text("""
        SELECT
            c.full_name,
            COALESCE(f.name, 'No Family') AS family_name,
            e.title AS event_title,
            l.name AS location_name,
            ce.involvement_type
        FROM character_events ce
        JOIN characters c ON ce.character_id = c.character_id
        LEFT JOIN families f ON c.family_id = f.family_id
        JOIN events e ON ce.event_id = e.event_id
        JOIN locations l ON e.location_id = l.location_id
        ORDER BY e.event_year, c.full_name
    """)
    rows = db.execute(sql).fetchall()
    print("\n--- Characters, Families, Events, and Locations (MULTI-JOIN) ---")
    for r in rows:
        print(f"{r.full_name} ({r.family_name}) | {r.event_title} @ {r.location_name} [{r.involvement_type}]")


def update_character_role(db):
    character_id = int(input("Enter character_id to update: ").strip())
    char = db.query(Character).filter(Character.character_id == character_id).first()
    if not char:
        print("Character not found.")
        return
    new_role = input("New role / title: ").strip()
    char.role_title = new_role
    db.commit()
    print(f"Updated {char.full_name} -> {char.role_title}")


def delete_character(db):
    character_id = int(input("Enter character_id to delete: ").strip())
    char = db.query(Character).filter(Character.character_id == character_id).first()
    if not char:
        print("Character not found.")
        return
    db.delete(char)
    db.commit()
    print(f"Deleted character ID={character_id}")


def read_view(db):
    rows = db.execute(text("SELECT * FROM character_family_view")).fetchall()
    print("\n--- VIEW: character_family_view ---")
    for r in rows:
        print(f"ID={r.character_id} | {r.full_name} | Role={r.role_title} | Status={r.alive_or_deceased} | Family={r.family_name}")


def call_stored_procedure(db):
    char_name = input("Character full name (e.g. Vito Corleone or Michael Corleone): ").strip()
    rows = db.execute(
        text("CALL get_quotes_by_name(:char_name)"),
        {"char_name": char_name},
    ).fetchall()
    print("\n--- STORED PROCEDURE results ---")
    for r in rows:
        print(f"{r.full_name}: \"{r.quote_text}\"")


def show_constraints_and_index(db):
    indexes = db.execute(text("SHOW INDEX FROM characters")).fetchall()
    print("\n--- INDEXES on characters ---")
    for idx in indexes:
        print(f"Key_name={idx.Key_name}, Column_name={idx.Column_name}, Non_unique={idx.Non_unique}")

    constraints = db.execute(text("""
        SELECT CONSTRAINT_NAME, CONSTRAINT_TYPE
        FROM information_schema.TABLE_CONSTRAINTS
        WHERE TABLE_SCHEMA = 'godfather_wiki' AND TABLE_NAME = 'characters'
    """)).fetchall()
    print("\n--- CONSTRAINTS on characters ---")
    for c in constraints:
        print(f"{c.CONSTRAINT_NAME} ({c.CONSTRAINT_TYPE})")


def main():
    init_db()
    db = SessionLocal()
    while True:
        print("\n=== The Godfather I — Terminal Demo ===")
        print("1. Create Character (INSERT + CHECK test)")
        print("2. Multi-JOIN Report (SELECT + 4 JOINs)")
        print("3. Update Character Role (UPDATE)")
        print("4. Delete Character (DELETE)")
        print("5. Read VIEW (character_family_view)")
        print("6. Call STORED PROCEDURE (get_quotes_by_name)")
        print("7. Show INDEX & CONSTRAINTS")
        print("0. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            create_character(db)
        elif choice == "2":
            multi_join_report(db)
        elif choice == "3":
            update_character_role(db)
        elif choice == "4":
            delete_character(db)
        elif choice == "5":
            read_view(db)
        elif choice == "6":
            call_stored_procedure(db)
        elif choice == "7":
            show_constraints_and_index(db)
        elif choice == "0":
            break
        else:
            print("Invalid option.")
    db.close()


if __name__ == "__main__":
    main()