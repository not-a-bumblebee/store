from db import engine, Session
from models import Base, Product, Category,Customer
from sqlalchemy import select
import csv


def main():
    Base.metadata.create_all(engine)
    print("Hello from store!")

def bobby_tables():
    Base.metadata.drop_all(engine)

def load_csv():
    with open("customers.csv", "r", newline="") as g:
        user_csv = list(csv.reader(g))

    with open("products.csv", "r", newline="") as f:
        product_csv = list(csv.reader(f))

    print(user_csv[0], product_csv[1])
    # session = Session()

    # for i in user_csv[:1]:
    #     session.add(Customer(name=i[0],phone=i[1]))
    # for i in product_csv[:1]:
    #     session.add(Product(name=i[0],price=i[1],inventory=i[2],category=i[3]))

    # session.commit()

    pass


def query_stock():
    session = Session()
    statement = select(Product).where(Product.inventory < 1)
    results = session.execute(statement)
    for prod in results.scalars():
        print(prod.name)


def query_customer_name(text):
    session = Session()
    statement = select(Product).where(Product.category.has(Category.name == text))
    results = session.execute(statement)
    for prod in results.scalars():
        print(prod.name)

    

if __name__ == "__main__":
    main()
    load_csv()
