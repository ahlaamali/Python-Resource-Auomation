
from src.ebs_auditor import audit_ebs
from src.ec2_auditor import audit_ec2
from src.cost_auditor import audit_ce

from reports.pdf_report_generator import export_ebs_to_csv,export_ce_to_csv,export_ec2_to_csv
from reports.pdf_report_generator import export_to_pdf

def main():
    volumes = audit_ebs("ca-central-1")
    volume_report = export_ebs_to_csv(volumes)  
    
    costs = audit_ce("us-east-1")
    cost_report = export_ce_to_csv(costs)
    
    instances = audit_ec2("us-east-1")
    instance_report = export_ec2_to_csv(instances)
    export_to_pdf(instances,volumes,costs)
    
    
    

    #pprint(response)
if __name__ == "__main__":
    main()
    
    
