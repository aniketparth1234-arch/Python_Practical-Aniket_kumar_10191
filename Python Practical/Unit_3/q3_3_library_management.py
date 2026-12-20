# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 3
# Question: 3.3 - OOP Library Management Capstone

from datetime import date, timedelta


class LibraryError(Exception):
    pass


class Book:
    def __init__(self, isbn, title, author):
        if not Book.is_valid_isbn(isbn):
            raise LibraryError(f"Invalid ISBN: {isbn}")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def is_valid_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

    def __str__(self):
        status = "Available" if self.available else "Issued"
        return f"{self.isbn:<16}{self.title:<26}{self.author:<20}{status}"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}      # isbn -> due_date
        self.fine = 0.0

    def __str__(self):
        return f"{self.member_id} {self.name} | borrowed={len(self.borrowed)} | fine=Rs.{self.fine:.2f}"


class Library:
    default_loan_days = 14
    FINE_PER_DAY = 5.0

    def __init__(self, name):
        self.name = name
        self.catalog = {}      # composition: Library HAS Books
        self.members = {}      # composition: Library HAS Members
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise LibraryError("Loan days must be positive")
        cls.default_loan_days = days

    def _record(self, text):
        self.log.append(f"{date.today()} | {text}")

    def add_book(self, book):
        self.catalog[book.isbn] = book
        self._record(f"Added book '{book.title}'")

    def add_member(self, member):
        self.members[member.member_id] = member
        self._record(f"Registered member {member.name}")

    def _get_member(self, mid):
        if mid not in self.members:
            raise LibraryError(f"Member {mid} not found")
        return self.members[mid]

    def _get_book(self, isbn):
        if isbn not in self.catalog:
            raise LibraryError(f"Book {isbn} not found")
        return self.catalog[isbn]

    def search(self, keyword):
        kw = keyword.lower()
        return [b for b in self.catalog.values() if kw in b.title.lower() or kw in b.author.lower()]

    def issue(self, mid, isbn, today=None):
        today = today or date.today()
        m, b = self._get_member(mid), self._get_book(isbn)
        if not b.available:
            raise LibraryError(f"'{b.title}' is currently unavailable")
        if len(m.borrowed) >= Member.MAX_BOOKS:
            raise LibraryError(f"{m.name} reached the borrowing limit ({Member.MAX_BOOKS})")
        if m.fine > 0:
            raise LibraryError(f"{m.name} has unpaid fine Rs.{m.fine:.2f}")
        b.available = False
        due = today + timedelta(days=self.default_loan_days)
        m.borrowed[isbn] = due
        self._record(f"ISSUE '{b.title}' to {m.name}, due {due}")
        return due

    def return_book(self, mid, isbn, today=None):
        today = today or date.today()
        m, b = self._get_member(mid), self._get_book(isbn)
        if isbn not in m.borrowed:
            raise LibraryError(f"{m.name} has not borrowed '{b.title}'")
        due = m.borrowed.pop(isbn)
        b.available = True
        late = max(0, (today - due).days)
        fine = late * self.FINE_PER_DAY
        m.fine += fine
        self._record(f"RETURN '{b.title}' by {m.name}, late days={late}, fine=Rs.{fine:.2f}")
        return fine

    def pay_fine(self, mid):
        m = self._get_member(mid)
        paid, m.fine = m.fine, 0.0
        self._record(f"FINE PAID Rs.{paid:.2f} by {m.name}")
        return paid


def main():
    lib = Library("City Central Library")
    for isbn, t, a in [("9780132350884", "Clean Code", "Robert Martin"),
                       ("9780134494166", "Clean Architecture", "Robert Martin"),
                       ("9780596007126", "Head First Design", "Eric Freeman"),
                       ("9781491957660", "Fluent Python", "Luciano Ramalho")]:
        lib.add_book(Book(isbn, t, a))
    lib.add_member(Member("M01", "Asha"))
    lib.add_member(Member("M02", "Rahul"))

    while True:
        print("\n===== LIBRARY MENU =====")
        print("1.List books 2.Search 3.Issue 4.Return 5.Member info 6.Pay fine "
              "7.Set loan days 8.Transaction log 9.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                for b in lib.catalog.values():
                    print(b)
            elif ch == "2":
                found = lib.search(input("Title/author keyword: "))
                print(*found, sep="\n") if found else print("No match.")
            elif ch == "3":
                due = lib.issue(input("Member ID: ").strip(), input("ISBN: ").strip())
                print("Issued. Due date:", due)
            elif ch == "4":
                mid, isbn = input("Member ID: ").strip(), input("ISBN: ").strip()
                days = input("Days after today the book is returned (0 = today): ").strip() or "0"
                fine = lib.return_book(mid, isbn, date.today() + timedelta(days=int(days)))
                print(f"Returned. Fine charged: Rs.{fine:.2f}")
            elif ch == "5":
                print(lib._get_member(input("Member ID: ").strip()))
            elif ch == "6":
                print(f"Paid Rs.{lib.pay_fine(input('Member ID: ').strip()):.2f}")
            elif ch == "7":
                Library.set_loan_days(int(input("New loan days: ")))
                print("Default loan days:", Library.default_loan_days)
            elif ch == "8":
                print(*lib.log, sep="\n")
            elif ch == "9":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")
        except (LibraryError, ValueError) as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
