from src.ebs_auditor import audit_ebs
from reports.pdf_report_generator import export_ebs_to_csv

"""
audit = audit_ebs("us-east-1")

print("EBS-Audit")
print(audit)
print("Number of volumes",len(audit))
"""
volumes = audit_ebs("ca-central-1")
export_ebs_to_csv(volumes)