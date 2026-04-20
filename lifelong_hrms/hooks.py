app_name = "lifelong_hrms"
app_title = "Lifelong HRMS"
app_publisher = "8848 Digital LLP"
app_description = "HRMS Customizations for Lifelong"
app_email = "shankar@8848digital.com"
app_license = "MIT"

# Includes in <head>

# include js, css files in header of desk.html
# app_include_css = "/assets/lifelong_hrms/css/lifelong_hrms.css"
# app_include_js = "lifelong.bundle.js"

# include js, css files in header of web template
# web_include_css = "/assets/lifelong_hrms/css/lifelong_hrms.css"
# web_include_js = "/assets/lifelong_hrms/js/lifelong_hrms.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "lifelong_hrms/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {}

# doctype_list_js = {
# 	"Attendance": "/lifelong_hrms/lifelong_hrms/customizations/attendance/attendance.js",
# 	"Employee Performance Feedback": "/lifelong_hrms/customizations/employee_performance_feedback/employee_performance_feedback_list.js",
# }

# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "lifelong_hrms.utils.jinja_methods",
# 	"filters": "lifelong_hrms.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "lifelong_hrms.install.before_install"
# after_install = "lifelong_hrms.install.after_install"

after_migrate = "lifelong_hrms.migrate.after_migrate"
# Uninstallation
# ------------

# before_uninstall = "lifelong_hrms.uninstall.before_uninstall"
# after_uninstall = "lifelong_hrms.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "lifelong_hrms.utils.before_app_install"
# after_app_install = "lifelong_hrms.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "lifelong_hrms.utils.before_app_uninstall"
# after_app_uninstall = "lifelong_hrms.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "lifelong_hrms.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"Exit Interview": "lifelong_hrms.lifelong_hrms.customizations.exit_interview.exit_interview.LifelongExitInterview",
# 	"Employee Separation": "lifelong_hrms.lifelong_hrms.customizations.employee_separation.overrides.emp_separation.LifelongEmployeeSeparation",
# 	"Employee Checkin": "lifelong_hrms.lifelong_hrms.customizations.employee_checkin.override.geo_location.LifelongEmployeeCheckin",
#     "Employee": "lifelong_hrms.lifelong_hrms.customizations.employee.employee.CustomEmployee",
# }
# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"Employee Separation": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.employee_separation.employee_separation.validate"
# 	},
# 	"Attendance": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.attendance.attendance.validate",
# 		"on_update": "lifelong_hrms.lifelong_hrms.customizations.attendance.attendance.on_update",
# 	},
# 	"Attendance Request": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.attendance_request.attendance_request.validate"
# 	},
# 	"Leave Application": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.leave_application.leave_application.validate",
#         "after_insert": "lifelong_hrms.lifelong_hrms.customizations.leave_application.leave_application.after_insert"

# 	},
# 	"Exit Interview": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.exit_interview.exit_interview.validate"
# 	},
# 	"Task": {
# 		"on_update": "lifelong_hrms.lifelong_hrms.customizations.task.task.on_update",
# 	},
# 	"Expense Claim": {
# 		"before_validate": "lifelong_hrms.lifelong_hrms.customizations.expense_claim.expense_claim.before_validate",
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.expense_claim.expense_claim.validate",
# 		"on_submit": "lifelong_hrms.lifelong_hrms.customizations.expense_claim.expense_claim.on_submit",
# 	},
# 	"Employee Checkin": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.employee_checkin.employee_checkin.validate"
# 	},
# 	"Custom Employee": {
# 		"autoname": "lifelong_hrms.lifelong_hrms.doc_events.custom_employee.autoname"
# 	},
#     "Appraisal Template": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.kra_template.kra_template.validate",
#         "after_insert": "lifelong_hrms.lifelong_hrms.customizations.kra_template.kra_template.after_insert"
# 	},
# 	"Appraisal": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.appraisal.appraisal.validate",
# 	},
# 	"Employee Performance Feedback": {
# 		"validate": "lifelong_hrms.lifelong_hrms.customizations.employee_performance_feedback.employee_performance_feedback.validate"
# 	},
#     "Employee": {
# 		"before_save": "lifelong_hrms.lifelong_hrms.customizations.employee.employee.before_save"
# 	},
# 	"User": {
# 		"before_save": "lifelong_hrms.lifelong_hrms.customizations.user.user.before_save"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
#     "daily": [
# 		"lifelong_hrms.lifelong_hrms.customizations.appraisal.doc_events.utility_functions.create_appraisals",
# 	], 
# 	"cron": {"0 0 * * *": ["lifelong_hrms.lifelong_hrms.essl.fetch_attendance.get_attendance_logs"],
#           "*/1 * * * *": [
#             "lifelong_hrms.lifelong_hrms.customizations.leave_application.doc_events.utility_functions.process_leave_queue"
#         ]},
# }

# before_tests = "lifelong_hrms.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"hrms.controllers.employee_boarding_controller.get_onboarding_details": "lifelong_hrms.lifelong_hrms.customizations.employee_separation.employee_separation.get_onboarding_details",
# 	"frappe.desk.form.utils.remove_attach": "lifelong_hrms.lifelong_hrms.overrides.attachment.remove_attach",
# 	"hrms.hr.doctype.appraisal.appraisal.get_feedback_history": "lifelong_hrms.lifelong_hrms.overrides.appraisal.get_feedback_history",
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Employee Resignation": "lifelong_hrms.lifelong_hrms.dashboards.employee_resignation_dashboard.get_data",
# 	"Exit Interview": "lifelong_hrms.lifelong_hrms.dashboards.exit_interview_dashboard.get_data",
# 	"Employee": "lifelong_hrms.lifelong_hrms.dashboards.employee_dashboard.get_data",
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["lifelong_hrms.utils.before_request"]
# after_request = ["lifelong_hrms.utils.after_request"]

# Job Events
# ----------
# before_job = ["lifelong_hrms.utils.before_job"]
# after_job = ["lifelong_hrms.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"lifelong_hrms.auth.validate"
# ]
# fixtures = [
#         {"dt": "Property Setter", "filters": [
#             [
#                 "name", "in", [
#                     "Appraisal-self_score-precision",
#                     "Appraisal-avg_feedback_score-precision"
#                 ]
#             ]
#         ]}
# ]

# fixtures = [
# 	{"dt": "Custom Field", "filters": [["module", "in", ["Lifelong HRMS"]]]},
# 	{"dt": "Property Setter", "filters": [["module", "=", "Lifelong HRMS"]]},
# ]
