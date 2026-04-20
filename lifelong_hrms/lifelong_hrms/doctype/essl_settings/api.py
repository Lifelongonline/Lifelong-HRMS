import frappe

from lifelong_hrms.lifelong_hrms.essl.fetch_attendance import get_attendance_logs


@frappe.whitelist()
def _get_attendance_logs(from_date=None, to_date=None):
	return frappe.enqueue(get_attendance_logs, timeout = 500, from_date=from_date, to_date=to_date)
