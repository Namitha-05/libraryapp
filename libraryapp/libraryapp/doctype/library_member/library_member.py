# Copyright (c) 2026, Namitha and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
class LibraryMember(Document):
   
    def before_save(self):
        self.fullname = f'{self.firstname} {self.lastname or ""}'

  

