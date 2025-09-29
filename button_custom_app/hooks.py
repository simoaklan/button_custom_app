app_name = "button_custom_app"
app_title = "Button Custom App"
app_publisher = "ALmaghlis"
app_description = "Custom app to add buttons and navigation"
app_email = "salahbagash98@gmail.com"
app_license = "mit"

workspace_list = [
    "إدارة الأصناف",
    "قسم الحسابات",
    "قسم المبيعات",
    "قسم المشتريات",
    "قسم المخازن"
]

fixtures = [
    {"doctype": "Workspace", "filters": [["name", "in", workspace_list]]},
    {"doctype": "Workspace Shortcut", "filters": [["parent", "in", workspace_list]]},
    {"doctype": "Workspace Link", "filters": [["parent", "in", workspace_list]]},
    {"doctype": "Workspace Chart", "filters": [["parent", "in", workspace_list]]},
    {"doctype": "Workspace Quick List", "filters": [["parent", "in", workspace_list]]},
    # ������ إضافة الـ Custom HTML Blocks
    {"doctype": "Custom HTML Block"},
    # ������ إضافة الربط بين الـ Workspaces و الـ Custom Blocks
    {"doctype": "Workspace Custom Block", "filters": [["parent", "in", workspace_list]]}
]
