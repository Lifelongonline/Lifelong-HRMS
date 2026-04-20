frappe.ui.form.on("ESSL Settings", {
	refresh: function (frm) {
		frm.add_custom_button("Sync Logs", () => {
			let dialog = new frappe.ui.Dialog({
				title: "Select From and To Date",
				fields: [
					{
						fieldname: "from_date",
						fieldtype: "Datetime",
						label: "From Date",
						reqd: 1,
					},
					{
						fieldname: "to_date",
						fieldtype: "Datetime",
						label: "To Date",
						reqd: 1,
					},
				],
				primary_action: function (data) {
					if (!data.from_date || !data.to_date) {
						frappe.throw(__("From and To Date is mandatory"));
					}
					frappe.call({
						method: "lifelong_hrms.lifelong_hrms.doctype.essl_settings.api._get_attendance_logs",
						args: {
							from_date: data.from_date,
							to_date: data.to_date,
						},
						freeze: 1,
						freeze_message: "Syncing...",
						callback(r) {
							console.log(r);
						},
					});
					dialog.hide();
				},
			});
			dialog.show();
		});
	},
	scheduler_time(frm) {
		const field = frm.get_field("scheduler_time");
		field.set_df_property(
			"description",
			__("SLA will be applied based on the configured schedule")
		);
	},
});
