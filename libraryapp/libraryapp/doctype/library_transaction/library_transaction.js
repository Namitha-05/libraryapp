frappe.ui.form.on("Library Transaction", {
    refresh(frm) {

        if (!frm.is_new()) {

            frm.add_custom_button("Update Books", () => {

                let dialog = new frappe.ui.Dialog({
                    title: "Update Books",
                    size: "large",
                    fields: [
                        {
                            fieldname: "books_table",
                            fieldtype: "Table",
                            label: "Books",
                            cannot_add_rows: false,
                            in_place_edit: true,
                            fields: [
                                {
                                    fieldtype: "Link",
                                    fieldname: "book",
                                    label: "Book",
                                    options: "Book",
                                    in_list_view: 1,
                                    reqd: 1
                                }
                            ]
                        }
                    ],

                    primary_action_label: "Add Books",

                    primary_action(values) {

                        // ✅ collect existing books
                        let existing_books = new Set();

                        (frm.doc.books || []).forEach(row => {
                            existing_books.add(row.book);
                        });

                        // ✅ add only new books
                        (values.books_table || []).forEach(row => {

                            if (!existing_books.has(row.book)) {
                                let child = frm.add_child("books");
                                child.book = row.book;
                            }
                        });

                        frm.refresh_field("books");
                        frm.save();
                        dialog.hide();
                    }
                });

                // ✅ load existing books into dialog
                let dialog_data = [];

                (frm.doc.books || []).forEach(row => {
                    dialog_data.push({
                        book: row.book
                    });
                });

                dialog.fields_dict.books_table.df.data = dialog_data;
                dialog.fields_dict.books_table.grid.refresh();

                dialog.show();
            });
        }
    }
});
