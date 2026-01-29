from frappe.model.document import Document
import frappe
from frappe.utils import today, add_days, getdate


class LibraryMembership(Document):

    def validate(self):
        self.validate_membership_dates()

    def validate_membership_dates(self):

        if not self.package:
            frappe.throw("Please select a Membership Package")

        # fetch package details
        package = frappe.db.get_value(
            "Library package",
            self.package,
            ["amount", "duration"],
            as_dict=True
        )

        if not package:
            frappe.throw("Invalid Membership Package")

        # set from date
        if not self.from_date:
            self.from_date = today()

        allowed_to_date = add_days(self.from_date, int(package.duration))

        # ❌ BLOCK manual extended date
        if self.to_date and getdate(self.to_date) > getdate(allowed_to_date):
            frappe.throw(
                f"Membership duration exceeded.<br>"
                f"Maximum allowed till: <b>{allowed_to_date}</b>"
            )

        # auto-set correct to_date
        self.to_date = allowed_to_date

        # set amount
        self.amount_paid = package.amount
