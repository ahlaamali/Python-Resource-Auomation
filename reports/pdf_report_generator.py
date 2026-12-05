import csv

def export_ce_to_csv(costs):
    with open("reports/cost_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "service",
            "environment",
            "start_date",
            "end_date",
            "unblended_cost",
            "currency",
            "estimated"
        ])

        writer.writeheader()
        writer.writerows(costs)
    print("Cost report exported.")
    
def export_ec2_to_csv(instances):
    with open("reports/ec2_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(file,fieldnames=[
            "instance_id",
            "name",
            "instance_type",
            "launch_time",
            "state",
            "region",
            "availability_zone"    
        ])
        
        writer.writeheader()
        writer.writerows(instances)
    print("EC2 instance report generated.")


    

def export_ebs_to_csv(volumes):
    with open("reports/ebs_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(file,fieldnames=[
            "Volume_id",
            "Availability_zone",
            "Volume_type",
            "State",
            "Encrypted",
            "Create_time",
            "Size",
            "Attached_instance_ids"
        ])
        
        writer.writeheader()
        writer.writerows(volumes)
    print("EBS instance report generated.")


#-------Agenetic aid in creating visual report-----#
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet



def export_to_pdf(instances, volumes, costs):

    pdf = SimpleDocTemplate("aws_audit_report.pdf")
    styles = getSampleStyleSheet()
    content = []

    # Title
    content.append(Paragraph("AWS Resource Audit Report", styles["Title"]))
    content.append(Spacer(1, 20))

    # Summary
    content.append(Paragraph("Audit Summary", styles["Heading2"]))

    summary = [
        ["Resource", "Total"],
        ["EC2 Instances", len(instances)],
        ["EBS Volumes", len(volumes)],
        ["Cost Records", len(costs)]
    ]

    content.append(make_table(summary))
    content.append(Spacer(1, 20))

    # EC2
    content.append(Paragraph("EC2 Instances", styles["Heading2"]))

    ec2 = [["Instance ID", "Name", "Type", "State"]]

    for item in instances:
        ec2.append([
            item["instance_id"],
            item.get("name") or "Unnamed",
            item["instance_type"],
            item["state"]
        ])

    if not instances:
        ec2.append(["No instances found", "", "", ""])

    content.append(make_table(ec2))
    content.append(Spacer(1, 20))

    # EBS
    content.append(Paragraph("EBS Volumes", styles["Heading2"]))

    ebs = [["Volume ID", "Type", "State", "Size (GB)"]]

    for item in volumes:
        ebs.append([
            item["volume_id"],
            item["volume_type"],
            item["state"],
            item["size"]
        ])

    if not volumes:
        ebs.append(["No volumes found", "", "", ""])

    content.append(make_table(ebs))
    content.append(Spacer(1, 20))

    # Costs
    content.append(Paragraph("AWS Costs", styles["Heading2"]))

    cost_data = [["Service", "Cost", "Currency"]]

    for item in costs:
        cost_data.append([
            item["service"],
            item["unblended_cost"],
            item["currency"]
        ])

    if not costs:
        cost_data.append(["No cost records found", "", ""])

    content.append(make_table(cost_data))

    pdf.build(content)

    print("PDF report generated successfully!")


def make_table(data):

    table = Table(data, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.lightgrey]),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    return table
