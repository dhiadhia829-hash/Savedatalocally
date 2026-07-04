import sqlite3

DB_NAME = "expenses.db"


def connect():
    return sqlite3.connect(DB_NAME)


def setup_db():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT
        )
    """)
    conn.commit()
    conn.close()


def add_expense():
    item = input("what did you buy? ")
    amount = input("how much? ")
    category = input("category (food, transport, etc): ")

    try:
        amount = float(amount)
    except ValueError:
        print("that's not a number")
        return

    conn = connect()
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses (item, amount, category) VALUES (?, ?, ?)",
                (item, amount, category))
    conn.commit()
    conn.close()
    print("saved")


def show_expenses():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT id, item, amount, category FROM expenses")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("no expenses yet")
        return

    total = 0
    for row in rows:
        id, item, amount, category = row
        print(f"{id}. {item} - ${amount:.2f} ({category})")
        total += amount

    print(f"\ntotal spent: ${total:.2f}")


def delete_expense():
    show_expenses()
    choice = input("delete which id? ")
    if not choice.isdigit():
        print("not a number")
        return

    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = ?", (choice,))
    conn.commit()
    conn.close()
    print("deleted")


def main():
    setup_db()

    while True:
        print("\n1. show expenses")
        print("2. add expense")
        print("3. delete expense")
        print("4. quit")

        choice = input("choose an option: ")

        if choice == "1":
            show_expenses()
        elif choice == "2":
            add_expense()
        elif choice == "3":
            delete_expense()
        elif choice == "4":
            break
        else:
            print("invalid option")


if __name__ == "__main__":
    main()
