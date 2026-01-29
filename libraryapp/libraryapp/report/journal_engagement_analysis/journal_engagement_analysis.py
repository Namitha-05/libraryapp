# Copyright (c) 2026, Namitha
# For license information, please see license.txt

import frappe


def execute(filters=None):

    columns = [
        {
            "label": "Member",
            "fieldname": "library_member",
            "fieldtype": "Link",
            "options": "Library Member",
            "width": 180
        },
        {
            "label": "Journal",
            "fieldname": "book",
            "fieldtype": "Link",
            "options": "Book",
            "width": 200
        },
        {
            "label": "Access Count",
            "fieldname": "total",
            "fieldtype": "Int",
            "width": 130
        },
        {
            "label": "Engagement Level",
            "fieldname": "engagement",
            "fieldtype": "Data",
            "width": 160
        }
    ]

    transactions = frappe.db.sql("""
        SELECT
            library_member,
            book,
            COUNT(*) AS total
        FROM `tabLibrary Transaction`
        GROUP BY library_member, book
    """, as_dict=True)

    data = []

    for t in transactions:

        if t.total >= 5:
            engagement = "High"
        elif t.total >= 2:
            engagement = "Medium"
        else:
            engagement = "Low"

        data.append({
            "library_member": t.library_member,
            "book": t.book,
            "total": t.total,
            "engagement": engagement
        })

    return columns, data
