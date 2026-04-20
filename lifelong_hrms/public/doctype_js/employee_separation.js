frappe.ui.form.on("Employee Separation", {
    refresh: function(frm){
        frm.trigger("add_custom_connections"),
        frm.trigger("add_custom_connections_resignation")
    },
    add_custom_connections(frm){
        if(frm.is_new()){
            return
        }
        let show_connections = false
        let count_tag = $(frm.dashboard.transactions_area).find(".exit-interview-count")
        if(count_tag){
            count_tag.removeClass("hidden")
        }
        let connection_html = `
            <div class="document-link-badge hidden exit-interview-link" data-doctype="Exit Interview">
                <span class="count exit-interview-count">1</span>
                <a class="badge-link" href="/app/exit-interview/${frm.doc.exit_interview_link}">Exit Interview</a>
            </div>
        `

        let div = document.createElement("div")
        div.setAttribute("class", "document-link")
        div.setAttribute("data-doctype", "Exit Interview")
        div.innerHTML = connection_html
        if(!frm.exit_int_connections_added){
            let connection_column = $(frm.dashboard.transactions_area).find(".col-md-4")
            if(!connection_column || (connection_column && !connection_column.length)){
                connection_column = frm.dashboard.transactions_area
            }
            if(frm.doc.exit_interview_link){
                connection_column.append(div)
                frm.exit_int_connections_added = true
            }
        }
        let exit_int_link = $(frm.dashboard.transactions_area).find(".exit-interview-link")
        if(frm.doc.exit_interview_link){
            exit_int_link.removeClass("hidden")
            show_connections = true
        }

        if(show_connections){
            frm.$wrapper.find(".form-dashboard").find(".form-links").removeClass("hide-control")
        }
    },
    add_custom_connections_resignation(frm){
        if(frm.is_new()){
            return
        }
        let show_connections = false
        let count_tag = $(frm.dashboard.transactions_area).find(".employee-resignation-count")
        if(count_tag){
            count_tag.removeClass("hidden")
        }
        let connection_html = `
            <div class="document-link-badge hidden employee-resignation-link" data-doctype="Employee Resignation">
                <span class="count employee-resignation-count">1</span>
                <a class="badge-link" href="/app/employee-resignation/${frm.doc.custom_employee_resignation}">Employee Resignation</a>
            </div>
        `

        let div = document.createElement("div")
        div.setAttribute("class", "document-link")
        div.setAttribute("data-doctype", "Employee Resignation")
        div.innerHTML = connection_html
        if(!frm.emp_reg_connections_added){
            let connection_column = $(frm.dashboard.transactions_area).find(".col-md-4")
            if(!connection_column || (connection_column && !connection_column.length)){
                connection_column = frm.dashboard.transactions_area
            }
            if(frm.doc.custom_employee_resignation){
                connection_column.append(div)
                frm.emp_reg_connections_added = true
            }
        }
        let exit_int_link = $(frm.dashboard.transactions_area).find(".employee-resignation-link")
        if(frm.doc.custom_employee_resignation){
            exit_int_link.removeClass("hidden")
            show_connections = true
        }

        if(show_connections){
            frm.$wrapper.find(".form-dashboard").find(".form-links").removeClass("hide-control")
        }
    }
})