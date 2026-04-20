frappe.ui.form.on("Exit Interview", {
    refresh: function(frm){
        setTimeout(()=>{
            frm.remove_custom_button(__('Send Exit Questionnaire'))
        }, 10)
        if(frm.doc.docstatus == 1 && frm.doc.employee_status == "Exit Confirmed"){
            frm.add_custom_button(__("Employee Separation"), ()=>{
                let doc = frappe.model.get_new_doc("Employee Separation")
                doc.employee = frm.doc.employee
                doc.company = frm.doc.company
                doc.exit_interview_link = frm.doc.name
                doc.custom_employee_resignation = frm.doc.employee_resignation
                doc.relieving_date = frm.doc.relieving_date
                doc.reliving_type = frm.doc.custom_relieving_date_
                frappe.model.sync(doc)
                frappe.set_route("Form", doc.doctype, doc.name)
            })
        }
        //Delete employee on_change event written in hrms app, to remove the validation of relieving data.
        delete frappe.ui.form.handlers["Exit Interview"]["employee"]
        frm.trigger("add_custom_connections")
    },
    add_custom_connections(frm){
        if(!frm.doc.employee_resignation){
            return
        }
        let count_tag = $(frm.dashboard.transactions_area).find(".emp-resg-count")
        if(count_tag){
            count_tag.removeClass("hidden")
        }
        let connection_html = `
            <div class="document-link-badge" data-doctype="Employee Resignation">
                <span class="count emp-resg-count">1</span>
                <a class="badge-link" href="/app/employee-resignation/${frm.doc.employee_resignation}">Employee Resignation</a>
            </div>
        `

        let div = document.createElement("div")
        div.setAttribute("class", "document-link")
        div.setAttribute("data-doctype", "Employee Resignation")
        div.innerHTML = connection_html
        if(!frm.custom_connections_added){
            let connection_column = $(frm.dashboard.transactions_area).find(".col-md-4")
            connection_column.append(div)
            frm.custom_connections_added = true
        }
    }
})