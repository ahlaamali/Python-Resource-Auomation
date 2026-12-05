from src.aws_client import get_ec2_client


instance_name = None

def audit_ec2(region):
    ec2_client = get_ec2_client(region)
    paginator = ec2_client.get_paginator("describe_instances")
    instances = []

    for page in paginator.paginate():
        for reservation in page["Reservations"]:
            for instance in reservation["Instances"]:

                instance_name = None

                for tag in instance.get("Tags", []):
                    if tag["Key"] == "Name":
                        instance_name = tag["Value"]
                        break

                instance_info = {
                    "instance_id": instance["InstanceId"],
                    "name": instance_name,
                    "instance_type": instance["InstanceType"],
                    "launch_time": instance["LaunchTime"],
                    "state": instance["State"]["Name"],
                    "region": region,
                    "availability_zone": instance["Placement"]["AvailabilityZone"]
                }

                instances.append(instance_info)

    return instances
        