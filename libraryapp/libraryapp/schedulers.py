import frappe
from frappe.utils import nowdate
def notify_new_articles():
    today = nowdate()

    new_articles = frappe.db.get_all(
        "Book",
        filters={
            "creation": [">=", f"{today} 00:00:00"]
        },
        fields=["book_name", "total_quantity"]
    )

    if not new_articles:
        return

    article_list = ""
    for book in new_articles:
        article_list += f"- {book.book_name} (Qty: {book.total_quantity})<br>"

    frappe.sendmail(
        recipients=["namitha2062005@gmail.com"],
        subject="New Books Added Today",
        message=f"""
            Hello Admin,<br><br>
            New books added today:<br><br>
            {article_list}<br><br>
            Library System
        """
    )
def update_membership_status():
    today = nowdate()

    memberships = frappe.db.get_all(
        "Library Membership",
        filters={
            "to_date": ["<", today],
            "status": "Active"
        },
        fields=["name"]
    )

    for m in memberships:
        frappe.db.set_value(
            "Library Membership",
            m.name,
            "status",
            "Expired"
        )

    if memberships:
        frappe.db.commit()
