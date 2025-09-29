import frappe

def create_my_workspace():
    doc = frappe.new_doc('Workspace')
    doc.name = 'الإعدادات-Administrator'
    doc.title = 'الإعدادات'
    doc.is_standard = 1
    doc.for_user = 'Administrator'
    doc.insert()
    frappe.db.commit()