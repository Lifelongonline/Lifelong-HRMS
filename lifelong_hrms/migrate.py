import json
import os

import frappe
from frappe.custom.doctype.property_setter.property_setter import make_property_setter


def after_migrate():
	# make_custom_fields()
	create_exit_interview_workflow()
	# make_exit_interview_property_setter()
	# make_attendance_request_property_setter()
	# make_leave_application_property_setter()
	create_custom_fields()
	create_property_setter()
	schedular_time()


def create_custom_fields():
	CUSTOM_FIELDS = {}
	print("Creating/Updating Custom Fields....")
	path = os.path.join(os.path.dirname(__file__), "lifelong_hrms/custom_fields")
	for file in os.listdir(path):
		with open(os.path.join(path, file), "r") as f:
			CUSTOM_FIELDS.update(json.load(f))
	from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

	create_custom_fields(CUSTOM_FIELDS)


def create_property_setter():
	print("Creating/Updating Property Setters....")
	path = os.path.join(os.path.dirname(__file__), "lifelong_hrms/property_setters")
	for file in os.listdir(path):
		with open(os.path.join(path, file), "r") as f:
			property_setters = json.load(f)
			for doctype, properties in property_setters.items():
				for args in properties:
					if not args.get("doctype"):
						args["doctype"] = doctype
					make_property_setter(**args)


# def make_custom_fields():
#     field_list = {
#         "Exit Interview": [
#             {
#                 "fieldname": "employee_resignation",
#                 "label": "Employee Resignation",
#                 "fieldtype": "Link",
#                 "options": "Employee Resignation",
#                 "read_only": 1,
#                 "insert_after": "email",
#             }
#         ],
#         "Employee Separation": [
#             {
#                 "fieldname": "exit_interview_link",
#                 "label": "Exit Interview",
#                 "fieldtype": "Link",
#                 "options": "Exit Interview",
#                 "read_only": 1,
#                 "insert_after": "boarding_begins_on",
#             }
#         ],
# "Employee Boarding Activity": [
#     {
#         "fieldname": "task_status",
#         "label": "Task Status",
#         "fieldtype": "Data",
#         "read_only": 1,
#         "insert_after": "task",
#     },
#     {
#         "fieldname": "task_description",
#         "label": "Task Description",
#         "fieldtype": "Small Text",
#         "read_only": 1,
#         "insert_after": "task_status",
#     }
# ]
#     }
#     create_custom_fields(field_list)


def create_workflow_state():
	states = [
		{"workflow_state_name": "Pending", "style": "Warning"},
		{"workflow_state_name": "Scheduled", "style": "Info"},
		{"workflow_state_name": "Completed", "style": "Success"},
		{"workflow_state_name": "Cancelled", "style": "Danger"},
	]
	for i in states:
		if not frappe.db.exists("Workflow State", i["workflow_state_name"]):
			doc = frappe.new_doc("Workflow State")
			doc.update(i)
			doc.insert()


def create_workflow_action_master():
	actions = ["Schedule", "Complete", "Cancel"]
	for i in actions:
		if not frappe.db.exists("Workflow Action Master", i):
			doc = frappe.new_doc("Workflow Action Master")
			doc.update({"workflow_action_name": i})
			doc.insert()


def create_exit_interview_workflow():
	if frappe.db.exists("Workflow", "Exit Interview"):
		return

	create_workflow_state()
	create_workflow_action_master()

	states = [
		{
			"state": "Pending",
			"doc_status": 0,
			"update_field": "status",
			"update_value": "Pending",
			"allow_edit": "All",
		},
		{
			"state": "Scheduled",
			"doc_status": 0,
			"update_field": "status",
			"update_value": "Scheduled",
			"allow_edit": "All",
		},
		{
			"state": "Completed",
			"doc_status": 1,
			"update_field": "status",
			"update_value": "Completed",
			"allow_edit": "All",
		},
		{
			"state": "Cancelled",
			"doc_status": 2,
			"update_field": "status",
			"update_value": "Cancelled",
			"allow_edit": "All",
		},
	]

	transitions = [
		{
			"state": "Pending",
			"action": "Schedule",
			"next_state": "Scheduled",
			"allow_self_approval": 0,
			"allowed": "All",
		},
		{
			"state": "Scheduled",
			"action": "Complete",
			"next_state": "Completed",
			"allow_self_approval": 0,
			"allowed": "All",
		},
		{
			"state": "Completed",
			"action": "Cancel",
			"next_state": "Cancelled",
			"allow_self_approval": 0,
			"allowed": "All",
		},
	]

	workflow = frappe.new_doc("Workflow")
	workflow.update(
		{
			"workflow_name": "Exit Interview",
			"document_type": "Exit Interview",
			"is_active": 1,
			"send_email_alert": 1,
			"states": states,
			"transitions": transitions,
			"workflow_state_field": "status",
		}
	)
	workflow.insert()


# def make_exit_interview_property_setter():
#     make_property_setter(
#         "Exit Interview", "relieving_date", "fetch_if_empty", 1, "Check"
#     )
#     make_property_setter("Exit Interview", "relieving_date", "read_only", 0, "Check")
#     make_property_setter("Exit Interview", "status", "read_only", 1, "Check")


# def make_attendance_request_property_setter():
#     make_property_setter(
#         "Attendance Request",
#         "employee",
#         "read_only_depends_on",
#         """eval: !(frappe.user.has_role("System Manager") || frappe.user.has_role("HR Manager"))""",
#         "Text",
#     )

# def make_leave_application_property_setter():
#     make_property_setter(
#         "Leave Application",
#         "employee",
#         "read_only_depends_on",
#         """eval: !(frappe.user.has_role("System Manager") || frappe.user.has_role("HR Manager"))""",
#         "Text",
#     )


def schedular_time():
	essl = frappe.get_doc("ESSL Settings")
	essl.set_scheduler()
	print("ESSL Schedulers Setted Successfully")
