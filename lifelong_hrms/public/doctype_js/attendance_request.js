frappe.ui.form.on("Attendance Request", {
    refresh: function(frm){
        if(frm.is_new()){
            frappe.db.get_value("Employee", {"user_id": frappe.session.user}, "name").then((r)=>{
                frm.set_value("employee", r.message.name)
            })
        }
    }
})