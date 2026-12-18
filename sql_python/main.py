from sqlalchemy import create_engine, MetaData, Table,insert,select,update,delete

engine = create_engine(
    "postgresql+psycopg://postgres:het21200@localhost:5432/library_db"
)

metadata = MetaData()

metadata.reflect(bind=engine)

books = metadata.tables["books"]

#insert

with engine.connect() as connection:

    query = insert(books).values(
        title="xyz",
        author="het",
        quantity=50

    )

    connection.execute(query)
    connection.commit()
    print("Book inserted Sucessfully")

#  select

with engine.connect() as connection:

    query = select(books)

    result = connection.execute(query)

    for book in result:
        print(book)



# update

with engine.connect() as connection:

    query = (
        update(books)
        .where(books.c.book_id == 1)
        .values(quantity=10)
    )

    res = connection.execute(query)
    connection.commit()
    res.rowcount
    if res.rowcount ==  0:
        print("book Doesnt exist")

# delete

with engine.connect() as connection:

    query = delete(books).where(books.c.book_id == 1)

    resu = connection.execute(query)
    connection.commit()
    res.rowcount
    if res.rowcount ==  0:
        print("book Doesnt exist")