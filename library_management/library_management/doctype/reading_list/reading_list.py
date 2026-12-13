# Copyright (c) 2026, Sudip Khatiwada and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ReadingList(Document):
    def validate(self):
        seen = set()
        for row in self.items:
            if row.article in seen:
                frappe.throw(f"Row {row.idx}: {row.article} is already in this list")
            seen.add(row.article)