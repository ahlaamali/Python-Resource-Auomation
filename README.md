# AWS Resource & Cost Auditor

A Python automation tool that audits AWS resources and monitors cloud spending to help identify resources that may need attention.

The tool retrieves information about EC2 instances and EBS volumes, identifies stopped instances and unattached volumes, and uses AWS Cost Explorer to retrieve account spending data. It then generates reports in JSON and CSV formats.

This project helped me develop experience with Python automation, AWS services, IAM permissions, cloud APIs, cost monitoring, scripting, debugging and testing.

## Tech Stack

**Programming Language:** Python

**AWS SDK:** Boto3

**AWS Services:** Amazon EC2, Amazon EBS, AWS Cost Explorer, AWS IAM

**Data & Reporting:** JSON, CSV

**Testing & Development:** pytest, logging, exception handling, Git, GitHub

## Resource Audit Process
```text
1. Connect to AWS using Boto3.
2. Retrieve EC2 instance information.
3. Retrieve EBS volume information.
4. Identify stopped instances and unattached volumes.
5. Retrieve account spending data using AWS Cost Explorer.
6. Organize costs by AWS service and date.
7. Generate JSON and CSV reports.
```

## Lessons Learned

**Working with AWS services and Boto3.** Learning how to connect Python applications to AWS, retrieve resource information and work with AWS APIs.

**IAM permission configuration and troubleshooting.** Resolving AccessDenied errors by creating a custom IAM policy, attaching it to an IAM group and testing AWS access through the CLI.

**Understanding cloud cost monitoring.** Learning how to use AWS Cost Explorer to retrieve account spending data and organize costs by service.

**Working with Python automation and reporting.** Using Python to automate resource audits, process API responses and generate reports in JSON and CSV formats.

**Creating an accessible user interface.** Leveraging agenetic tools to present AWS resource information and cost reports in a simpler, more understandable way for users without a technical background.

**Debugging and testing.** Learning how to handle AWS API errors, use logging and test individual functions to make the application more reliable.

