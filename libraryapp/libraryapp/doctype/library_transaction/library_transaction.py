import frappe
from frappe.model.document import Document


class LibraryTransaction(Document):

    # --------------------------------------------------
    # BEFORE SUBMIT
    # --------------------------------------------------
    def before_submit(self):
        self.validate_membership()
        self.validate_books_availability()
        self.issue_books()

    # --------------------------------------------------
    # BEFORE CANCEL
    # --------------------------------------------------
    def before_cancel(self):
        self.return_books()

    # --------------------------------------------------
    # MEMBERSHIP VALIDATION
    # --------------------------------------------------
    def validate_membership(self):

        exists = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": 1,
                "from_date": ("<=", self.date),
                "to_date": (">", self.date),
            }
        )

        if not exists:
            frappe.throw("Member does not have an active membership")

    # --------------------------------------------------
    # BOOK AVAILABILITY CHECK
    # --------------------------------------------------
    def validate_books_availability(self):

        if not self.books:
            frappe.throw("Please add at least one book")

        for row in self.books:

            book = frappe.get_doc("Book", row.book)

            if book.available_quantity <= 0:
                frappe.throw(
                    f"Book '{book.book_name}' is not available"
                )

    # --------------------------------------------------
    # ISSUE BOOKS
    # --------------------------------------------------
    def issue_books(self):

        for row in self.books:

            book = frappe.get_doc("Book", row.book)

            # issue
            book.issued_quantity = (book.issued_quantity or 0) + 1

            # save → validate() runs automatically
            book.save(ignore_permissions=True)

    # --------------------------------------------------
    # RETURN BOOKS (ON CANCEL)
    # --------------------------------------------------
    def return_books(self):

        for row in self.books:

            book = frappe.get_doc("Book", row.book)

            book.issued_quantity = (book.issued_quantity or 0) - 1

            if book.issued_quantity < 0:
                book.issued_quantity = 0

            book.save(ignore_permissions=True)
