import frappe


@frappe.whitelist()
def execute_function(*args, **kwargs):
    print("Hello World")
    print(kwargs)