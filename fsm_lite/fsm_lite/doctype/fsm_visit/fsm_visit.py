import frappe
from frappe.model.document import Document

class FSMVisit(Document):
	def after_insert(self):
		# Fungsi ini jalan otomatis SETELAH data Visit disimpan
		
		# 1. Update Status di FSM Task terkait menjadi 'Completed'
		frappe.db.set_value("FSM Task", self.fsm_task, "status", "Completed")
		
		# 2. Kirim pesan konfirmasi ke layar user
		frappe.msgprint(f"✅ Mantap! Task {self.fsm_task} otomatis ditandai SELESAI.")