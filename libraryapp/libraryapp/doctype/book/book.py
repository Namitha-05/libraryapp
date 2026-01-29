import frappe
from frappe.website.website_generator import WebsiteGenerator


class Book(WebsiteGenerator):

    def validate(self):

        self.total_quantity = self.total_quantity or 0
        self.issued_quantity = self.issued_quantity or 0

        self.available_quantity = (
            self.total_quantity - self.issued_quantity
        )

        if self.available_quantity < 0:
            frappe.throw("Available quantity cannot be negative")

        # auto status update
        if self.available_quantity > 0:
            self.status = "Available"
        else:
            self.status = "Issued"
