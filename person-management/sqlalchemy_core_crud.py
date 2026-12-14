from datetime import date
from sqlalchemy import Column
from sqlalchemy import Date
from sqlalchemy import Integer
from sqlalchemy import MetaData
from sqlalchemy import String
from sqlalchemy import Table
from sqlalchemy import Text
from sqlalchemy import create_engine
from sqlalchemy import delete
from sqlalchemy import insert
from sqlalchemy import select
from sqlalchemy import update

# Database connection
DATABASE_URL = (
    "postgresql+psycopg://username:password@localhost:5432/postgresql_database_user"
)

engine = create_engine(DATABASE_URL, echo=True)
metadata = MetaData()


# Table definition
table_user = Table(
    "person",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("full_name", String(100), nullable=False),
    Column("birth_date", Date),
    Column("email", String(100), unique=True, nullable=False),
    Column("address", Text),
)

# CREATE - Insert a new person
def insert_user(full_name: str, birth_date: date | None, email: str, address: str | None):
    insert_stmt = (
        insert(table_user)
        .values(
            full_name=full_name,
            birth_date=birth_date,
            email=email,
            address=address
        )
        .returning(table_user)
    )

    with engine.begin() as conn:
        result = conn.execute(insert_stmt)
        return result.fetchone()

# READ - Retrieve all persons
def select_all_users():
    select_stmt = select(table_user)

    with engine.connect() as conn:
        result = conn.execute(select_stmt)
        return result.fetchall()

# READ - Retrieve a person by ID
def select_user_by_id(user_id: int):
    select_stmt = (
        select(table_user)
        .where(table_user.c.id == user_id)
    )

    with engine.connect() as conn:
        result = conn.execute(select_stmt)
        return result.fetchone()

# UPDATE - Modify existing person data
def update_user(user_id: int, full_name: str, birth_date: date | None, email: str, address: str | None):
    update_stmt = (
        update(table_user)
        .where(table_user.c.id == user_id)
        .values(
            full_name=full_name,
            birth_date=birth_date,
            email=email,
            address=address
        )
        .returning(table_user)
    )

    with engine.begin() as conn:
        result = conn.execute(update_stmt)
        return result.fetchone()

# DELETE - Remove a person by ID
def delete_user(user_id: int):
    delete_stmt = (
        delete(table_user)
        .where(table_user.c.id == user_id)
        .returning(table_user)
    )

    with engine.begin() as conn:
        result = conn.execute(delete_stmt)
        return result.fetchone()

# Display all person records
if __name__ == "__main__":

    # READ - Display all person records
    persons = select_all_users()
    for person in persons:
        print(person)

    # CREATE - Insert a new person
    inserted = insert_user(
        full_name="Ethan Clark",
        birth_date=date(1991, 3, 15),
        email="ethan@example.com",
        address="Chicago"
    )
    print(inserted)

    # READ - Retrieve person by ID
    print(select_user_by_id(11))

    # UPDATE - Modify existing person data
    updated = update_user(
        user_id=11,
        full_name="Ethan Clark Jr.",
        birth_date=date(1991, 3, 14),
        email="clark@example.com",
        address="Seattle"
    )
    print(updated)

    # READ - Check updated person data
    print(select_user_by_id(11))

    # DELETE - Remove person by ID
    deleted = delete_user(user_id=11)
    print(deleted)