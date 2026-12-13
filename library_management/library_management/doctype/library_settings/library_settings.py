# Copyright (c) 2026, Sudip Khatiwada and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LibrarySettings(Document):
    def validate(self):
        if (self.loan_period or 0) < 1:
            frappe.throw("Loan Period must be at least 1 day")
        if (self.max_articles or 0) < 1:
            frappe.throw("Maximum Number of Issued Articles must be at least 1")