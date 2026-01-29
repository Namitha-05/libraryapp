frappe.ui.form.on("Library Transaction Book", {
    setup(frm) {

        frm.fields_dict.books.grid.get_field("book").get_query =
            function () {
                return {
                    filters: {
                        status: "Available",
                        available_quantity: [">", 0]
                    }
                };
            };
    }
});
