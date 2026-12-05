from src.ec2_auditor import audit_ec2
from reports.pdf_report_generator import export_ec2_to_csv

"""

audit = audit_ec2("us-east-1")
print("EC2 Audit:")
print(audit)
print("Number of instances:", len(audit))

"""

instances = audit_ec2("ca-central-1")

export_ec2_to_csv(instances)
