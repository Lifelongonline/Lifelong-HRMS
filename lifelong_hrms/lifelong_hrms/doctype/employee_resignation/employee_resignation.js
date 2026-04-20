// Copyright (c) 2024, 8848 Digital LLP and contributors
// For license information, please see license.txt

frappe.ui.form.on("Employee Resignation", {
	refresh: function (frm) {
		if (!frm.is_new()) {
			frappe.db.get_value("Employee", { user_id: frappe.session.user }, "name").then((r) => {
				if (r.message.name != frm.doc.employee) {
					frm.add_custom_button(__("Exit Interview"), () => {
						let doc = frappe.model.get_new_doc("Exit Interview");
						doc.employee = frm.doc.employee;
						doc.company = frm.doc.company;
						doc.date = frappe.datetime.now_date();
						doc.employee_resignation = frm.doc.name;
						frappe.model.sync(doc);
						frappe.set_route("Form", doc.doctype, doc.name);
					});
				}
			});
		} else {
			frappe.db.get_value("Employee", { user_id: frappe.session.user }, "name").then((r) => {
				frm.set_value("employee", r.message.name);
			});
		}
		frm.trigger("request_relieving_datepicker");
		frm.trigger("add_custom_connections");
		frm.trigger("resignation_date_datepicker");
		if (!(frappe.user.has_role("HR Manager") || frappe.user.has_role("HR User"))) {
			frm.set_df_property("resignation_date", "allow_on_submit", 0);
		}
	},

	request_relieving_datepicker: function (frm) {
		if (frm.is_new()) {
			frm.set_value("request_relieving_date", "");
		}

		// Fetch notice_number_of_days from the Employee doctype
		frappe.db.get_value(
			"Employee",
			frm.doc.employee,
			"notice_number_of_days",
			function (response) {
				let notice_number_of_days = (response.notice_number_of_days || 0) - 1;
				let maxDate = frappe.datetime.str_to_obj(
					frappe.datetime.add_days(frm.doc.resignation_date, notice_number_of_days)
				);
				let request_relieving_datepicker =
					frm.fields_dict.request_relieving_date.datepicker;
				request_relieving_datepicker?.update({
					minDate: frappe.datetime.str_to_obj(frm.doc.resignation_date),
					maxDate: maxDate,
				});
			}
		);
	},

	resignation_date_datepicker: function (frm) {
		// Check if the current user has the "HR Manager" role
		if (!(frappe.user.has_role("HR Manager") || frappe.user.has_role("HR User"))) {
			// User has HR Manager role, so allow date selection
			let resignation_date_datepicker = frm.fields_dict.resignation_date.datepicker;
			resignation_date_datepicker?.update({
				minDate: frappe.datetime.str_to_obj(frappe.datetime.now_date()),
			});
		}
	},
	resignation_date: function (frm) {
		frm.trigger("request_relieving_datepicker");
	},
	employee: function (frm) {
		frm.trigger("request_relieving_datepicker");
	},
	add_custom_connections(frm) {
		frappe.db
			.get_list("Exit Interview", {
				filters: { employee_resignation: frm.doc.name },
				pluck: "name",
			})
			.then((r) => {
				if (!r || (r && !r.length)) {
					return;
				}
				frappe.db
					.get_list("Employee Separation", {
						filters: { exit_interview_link: ["in", r] },
						pluck: "name",
					})
					.then((r) => {
						if (!r || (r && !r.length)) {
							return;
						}
						let count_tag = $(frm.dashboard.transactions_area).find(".emp-sep-count");
						if (count_tag) {
							count_tag.removeClass("hidden");
						}
						let connection_html = `
					<div class="document-link-badge" data-doctype="Employee Separation">
						<span class="count emp-sep-count">${r.length}</span>
						<a class="badge-link" onclick = 'frappe.set_route("List", "Employee Separation", {"name":["in", "${r}".toString().split(",")]})'>Employee Separation</a>
					</div>
				`;
						console.log(connection_html, r);
						let div = document.createElement("div");
						div.setAttribute("class", "document-link");
						div.setAttribute("data-doctype", "Employee Separation");
						div.innerHTML = connection_html;
						if (!frm.custom_connections_added) {
							let connection_column = $(frm.dashboard.transactions_area).find(
								".col-md-4"
							);
							connection_column.append(div);
							frm.custom_connections_added = true;
						}
					});
			});
	},
});
