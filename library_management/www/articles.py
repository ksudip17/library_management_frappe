import frappe


def get_context(context):
    context.articles = frappe.get_all(
        "Article",
        fields=["name", "author", "status"],
        order_by="creation desc",
    )
    context.no_cache = 1
    return context
