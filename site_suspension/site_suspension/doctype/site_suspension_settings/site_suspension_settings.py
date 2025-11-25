# Copyright (c) 2025, Enfono and contributors
# For license information, please see license.txt

from frappe.model.document import Document


class SiteSuspensionSettings(Document):
	def before_save(self):
		"""Clear auto_suspend_date when site is activated"""
		# Get the previous state of the document
		doc_before_save = self.get_doc_before_save()
		
		if doc_before_save:
			# Check if site is being activated (changed from suspended to active)
			was_suspended = bool(doc_before_save.get('is_suspended'))
			is_now_active = not bool(self.is_suspended)
			
			# If site was suspended and is now being activated, clear the auto_suspend_date
			if was_suspended and is_now_active:
				self.auto_suspend_date = None
		else:
			# If this is a new save and site is not suspended, clear auto_suspend_date
			# This handles the case when form is saved directly with is_suspended = 0
			if not self.is_suspended and self.auto_suspend_date:
				self.auto_suspend_date = None
