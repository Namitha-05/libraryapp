import frappe

def execute():
    """
    Migrate old transaction books into child table
    """

    transactions = frappe.get_all(
        "Library Transaction",
        fields=["name", "book"]
    )

    for tx in transactions:

        # skip empty values
        if not tx.book:
            continue

        # load full document
        doc = frappe.get_doc("Library Transaction", tx.name)

        # skip if already migrated
        if doc.books:
            continue

        # append child row
        child = doc.append("books", {})
        child.book = tx.book

        # save document
        doc.save(ignore_permissions=True)

    frappe.db.commit()
