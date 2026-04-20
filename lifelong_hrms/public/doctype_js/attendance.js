const hrms_onload=frappe.listview_settings["Attendance"].onload
frappe.listview_settings["Attendance"] = {
    add_fields: ["status", "attendance_date"],
    get_indicator: function (doc) {
        if (["Present", "Work From Home"].includes(doc.status)) {
            return [__(doc.status), "green", "status,=," + doc.status];
        } else if (["Absent", "On Leave"].includes(doc.status)) {
            return [__(doc.status), "red", "status,=," + doc.status];
        } else if (doc.status == "Half Day") {
            return [__(doc.status), "orange", "status,=," + doc.status];
        }
    },
    onload: function (listview) {
        // Check if the current user has the "System Manager" role
        if (frappe.user.has_role("System Manager")) {
            hrms_onload(listview)
        }
    }
};

frappe.ui.form.on("Attendance", {
    refresh: function(frm){
        if(!frm.is_new()){
            frm.add_custom_button(__("Employee Monthly working hrs summary report"), ()=>{
                frappe.set_route("query-report", "Employee Monthly working hrs summary report", {
                    employee: frm.doc.employee,
                    from_date: frm.doc.attendance_date,
                    to_date: frm.doc.attendance_date
                })
            }, __("View"))
        }
    }
})