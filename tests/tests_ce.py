from src.cost_auditor import audit_ce
from reports.pdf_report_generator import export_ce_to_csv

"""
audit = audit_ce("us-east-1")
print("Cost and Usage audit:")
print(audit)

"""

costs = audit_ce("us-east-1")
export_ce_to_csv(costs)
