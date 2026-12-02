app_name = "mtl_tims"
app_title = "Kenya Tims Intigration"
app_publisher = "MTSL"
app_description = " "
app_email = "info@multitech.co.ke"
app_license = "mit"
required_apps = ["erpnext"]

# Apps
# ------------------


# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
	{
		"name": "mtl_tims",
		"logo": "/assets/mtl_tims/images/etims.svg",
		"title": "eTims",
		"route": "/desk/etims",
		"has_permission": "mtl_tims.check_app_permission",
	}
]


# Fixtures 
# --------
fixtures = [
    {"dt": "eTims Quantity Packing"},
    {"dt": "eTims Unit Packing"},
    {"dt": "eTims Item Classification"},
    {"dt": "eTims Tax Mapping"},
    {"dt": "eTims Country Code"},
    # eTims Company Settings is site-specific (URL, TIN, API key) and is NOT shipped as a
    # fixture, so `bench migrate` never overwrites the live settings. See
    # etims_integration/settings_backup.py for the before/after migrate backup.
    # {"dt": "Workspace"},
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/mtl_tims/css/mtl_tims.css"
# app_include_js = "/assets/mtl_tims/js/mtl_tims.js"

# include js, css files in header of web template
# web_include_css = "/assets/mtl_tims/css/mtl_tims.css"
# web_include_js = "/assets/mtl_tims/js/mtl_tims.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "mtl_tims/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}
doctype_js = {
    # "Sales Invoice": "etims_integration/overrides/client/sales_invoice.js",
    # "Purchase Invoice": "etims_integration/overrides/client/purchase_invoice.js",
    # "Customer": "etims_integration/overrides/client/customer.js",
    # "Supplier": "etims_integration/overrides/client/supplier.js",
    # "Item": "etims_integration/overrides/client/items.js",
    # "BOM": "etims_integration/overrides/client/bom.js",
    # "Branch": "etims_integration/overrides/client/branch.js",
    # "UOM": "etims_integration/overrides/client/uom.js",
    # "Warehouse": "etims_integration/overrides/client/warehouse.js",
    # "Mode of Payment": "etims_integration/overrides/client/mode_of_payment.js",
    # "Stock Ledger Entry": "etims_integration/overrides/client/stock_ledger_entry.js",
    # "Price List": "etims_integration/overrides/client/price_list.js",
    # "Item Price": "etims_integration/overrides/client/item_price.js",
}

doctype_list_js = {
    # "Sales Invoice": "etims_integration/overrides/client/sales_invoice_list.js",
    # "Branch": "etims_integration/overrides/client/branch_list.js",
    # "UOM": "etims_integration/overrides/client/uom_list.js",
    # "Warehouse": "etims_integration/overrides/client/warehouse_list.js",
    # "Mode of Payment": "etims_integration/overrides/client/mode_of_payment_list.js",
    # "Supplier": "etims_integration/overrides/client/supplier_list.js",
    # "Price List": "etims_integration/overrides/client/price_list_list.js",
    # "Item Price": "etims_integration/overrides/client/item_price_list.js",
}
# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "mtl_tims/public/icons.svg"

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
# 	"methods": "mtl_tims.utils.jinja_methods",
# 	"filters": "mtl_tims.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "mtl_tims.install.before_install"

# Migration
# ------------
# Back up the live eTims settings before migrate and restore them afterwards
before_migrate = ["mtl_tims.etims_integration.settings_backup.backup_settings"]
after_migrate = ["mtl_tims.etims_integration.settings_backup.restore_settings"]
# after_install = "mtl_tims.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "mtl_tims.uninstall.before_uninstall"
# after_uninstall = "mtl_tims.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "mtl_tims.utils.before_app_install"
# after_app_install = "mtl_tims.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "mtl_tims.utils.before_app_uninstall"
# after_app_uninstall = "mtl_tims.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "mtl_tims.notifications.get_notification_config"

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

override_doctype_class = {
    "Customer": "mtl_tims.etims_integration.overrides.server.customer.EtimsCustomer"
}

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}

    "POS Invoice": {
        "before_save": [
            "mtl_tims.etims_integration.utils.before_save_"
        ],
        "before_submit": [
            "mtl_tims.etims_integration.overrides.server.pos_invoice.before_submit"
        ],
#         # "validate": [
#         #     "mtl_tims.mtl_tims.overrides.server.shared_overrides.validate"
#         # ],
        "before_cancel": [
            "mtl_tims.etims_integration.overrides.server.sales_invoice.before_cancel"
        ],
#         # "before_update_after_submit": [
#         #     "mtl_tims.mtl_tims.utils.before_save_"
#         # ],
    },
    "Sales Invoice": {
        "before_save": [
            "mtl_tims.etims_integration.utils.before_save_"
        ],
        "before_submit": [
            "mtl_tims.etims_integration.overrides.server.sales_invoice.before_submit"
        ],
#         # "validate": [
#         #     "mtl_tims.mtl_tims.overrides.server.shared_overrides.validate"
#         # ],
        "before_cancel": [
            "mtl_tims.etims_integration.overrides.server.sales_invoice.before_cancel"
        ],
#         # "before_update_after_submit": [
#         #     "mtl_tims.mtl_tims.utils.before_save_"
#         # ],
    },
    "Purchase Invoice": {
        "before_save": [
            "mtl_tims.etims_integration.utils.before_save_" 
        ],
        "before_submit": [
            "mtl_tims.etims_integration.overrides.server.purchase_invoice.before_submit"
        ],
        # "validate": [
        #     "mtl_tims.etims_integration.overrides.server.purchase_invoice.validate"
        # ],
        "before_cancel": [
            "mtl_tims.etims_integration.overrides.server.sales_invoice.before_cancel"
        ],
    },
    "Stock Reconciliation": {
        "before_submit": [
            "mtl_tims.etims_integration.overrides.server.stock_reconciliation.before_submit"
        ],
    },
    
    "Item": {
        # "on_update": [
        #     "mtl_tims.etims_integration.overrides.server.item.on_update"
        # ],
        "on_trash": [
            "mtl_tims.etims_integration.overrides.server.item.prevent_item_deletion"
        ],
    },
    # "Supplier": {custom_etims_taxation_type
    #     "on_update": [
    #         "mtl_tims.etims_integration.overrides.server.supplier.on_update"
    #     ],
    # },
    # "Customer": {
    #     "on_update": [
    #         "mtl_tims.etims_integration.overrides.server.customer.on_update"
    #     ],
    #     # "validate": [
    #     #     "mtl_tims.etims_integration.overrides.server.customer.validate"
    #     # ],
    # }
}

# Scheduled Tasks
# ---------------

scheduler_events = {
    "cron": {
        # Resend Purchase Invoices / Stock Reconciliations queued while eTims was unreachable
        "*/5 * * * *": [
            "mtl_tims.etims_integration.offline_queue.resend_queued_documents"
        ],
        # Delete bench/site log files older than 2 days
        "30 1 * * *": [
            "mtl_tims.etims_integration.log_cleanup.clean_old_logs"
        ],
    },
}

# scheduler_events = {
# 	"all": [
# 		"mtl_tims.tasks.all"
# 	],
# 	"daily": [
# 		"mtl_tims.tasks.daily"
# 	],
# 	"hourly": [
# 		"mtl_tims.tasks.hourly"
# 	],
# 	"weekly": [
# 		"mtl_tims.tasks.weekly"
# 	],
# 	"monthly": [
# 		"mtl_tims.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "mtl_tims.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "mtl_tims.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "mtl_tims.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["mtl_tims.utils.before_request"]
# after_request = ["mtl_tims.utils.after_request"]

# Job Events
# ----------
# before_job = ["mtl_tims.utils.before_job"]
# after_job = ["mtl_tims.utils.after_job"]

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
# 	"mtl_tims.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
