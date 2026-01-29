from frappe.model.document import Document
from datetime import date
import frappe


class LibraryTransaction(Document):

    def on_submit(self):
        self.create_penalty()


    def create_penalty(self):

        today = date.today()

        for row in self.books:

            # skip if not returned
            if not row.return_date:
                continue

            # no penalty if returned early
            if row.return_date <= row.due_date:
                continue

            # calculate late days
            late_days = (row.return_date - row.due_date).days

            penalty_amount = late_days * 10

            # create penalty document
            penalty = frappe.new_doc("Penalty")
            penalty.library_member = self.library_member
            penalty.library_transaction = self.name
            penalty.book = row.book
            penalty.late_days = late_days
            penalty.penalty_amount = penalty_amount
            penalty.penalty_date = today
            penalty.is_paid = 0

            penalty.insert(ignore_permissions=True)
