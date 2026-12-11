# Copyright (c) 2026, Sudip Khatiwada and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class LibraryMember(Document):
    def before_save(self):
        self.full_name = f"{self.first_name} {self.last_name or ''}".strip()