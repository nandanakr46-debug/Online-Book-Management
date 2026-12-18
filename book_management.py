import mysql.connector

try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="ROOT",
        database="bookstore"
    )

    cur = con.cursor()
    print("Database connected successfully")

except mysql.connector.Error as e:
    print("Database error:", e)

def insert_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock: "))

    query = """INSERT INTO books
    (title, author, category, price, stock)
     VALUES (%s, %s, %s, %s, %s)"""

    values = (title, author, category, price, stock)

    cur.execute(query, values)
    con.commit()

    print("Book inserted successfully")

insert_book()

def display_books():
    cur.execute("SELECT * FROM books")

    records = cur.fetchall()

    for book in records:
        print(book)

display_books()     

def search_book():
    book_id = int(input("Enter book ID: "))

    query = "SELECT * FROM books WHERE book_id = %s"

    cur.execute(query, (book_id,))

    record = cur.fetchone()

    if record:
        print(record)
    else:
        print("Book not found")
search_book()        
def update_price():
    book_id = int(input("Enter book ID: "))
    price = float(input("Enter new price: "))

    query = "UPDATE books SET price = %s WHERE book_id = %s"

    cur.execute(query, (price, book_id))
    con.commit()

    print("Records updated:", cur.rowcount)
update_price()    
def delete_book():
    book_id = int(input("Enter book ID: "))

    query = "DELETE FROM books WHERE book_id = %s"

    cur.execute(query, (book_id,))
    con.commit()

    if cur.rowcount > 0:
        print("Book deleted successfully")
    else:
        print("Book not found")
delete_book()        
def low_price_books():
    query = "SELECT * FROM books WHERE price < 500"

    cur.execute(query)

    records = cur.fetchall()

    for book in records:
        print(book)
low_price_books()

def category_count():
    query = """SELECT category, COUNT(*)
    FROM books
    GROUP BY category"""

    cur.execute(query)

    records = cur.fetchall()

    for book in records:
        print(book)
category_count()  
def second_highest():
    query = """SELECT DISTINCT price
    FROM books
    ORDER BY price DESC
    LIMIT 1 OFFSET 1"""

    cur.execute(query)

    record = cur.fetchone()

    if record:
        print("Second highest price:", record[0])
    else:
        print("Second highest price does not exist")
second_highest()  
while True:
    print("\n--- ONLINE BOOK MANAGEMENT ---")
    print("1. Insert Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Update Price")
    print("5. Delete Book")
    print("6. Books Below 500")
    print("7. Category Count")
    print("8. Second Highest Price")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        insert_book()

    elif choice == 2:
        display_books()

    elif choice == 3:
        search_book()

    elif choice == 4:
        update_price()

    elif choice == 5:
        delete_book()

    elif choice == 6:
        low_price_books()

    elif choice == 7:
        category_count()

    elif choice == 8:
        second_highest()

    elif choice == 9:
        print("Thank you!")
        break

    else:
        print("Invalid choice")     
cur.close()
con.close()

print("Database connection closed")               
