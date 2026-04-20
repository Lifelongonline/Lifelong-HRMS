frappe.ui.form.on('Public Policies', {
    refresh: function(frm) {
        if (frm.doc.document) {
            var pdfViewer = `<embed src="${frm.doc.document}" type="application/pdf" width="800px" height="850px" />`;
            cur_frm.set_df_property("preview", "options", pdfViewer);
        }
    }
});
