# Copyright (c) 2026, Sudip Khatiwada and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LibraryMember(Document):
    def before_save(self):
        self.full_name = self.get_full_name()

    def get_full_name(self):
        return f"{self.first_name} {self.last_name or ''}".strip()

    def get_active_membership(self):
        """Return the name of an active, submitted membership, or None."""
        return frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.name,
                "docstatus": 1,
                "to_date": (">", frappe.utils.today()),
            },
        )