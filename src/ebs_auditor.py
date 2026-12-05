from src.aws_client import get_ec2_client




def audit_ebs(region):
    ebs_client = get_ec2_client(region)
    paginator = ebs_client.get_paginator("describe_volumes")
    volumes = []
    
    for page in paginator.paginate():
        for volume in page["Volumes"]:

            volume_info = {
                "Volume_id": volume["VolumeId"],
                "Availability_zone": volume["AvailabilityZone"],
                "Volume_type": volume["VolumeType"],
                "State": volume["State"],
                "Encrypted": volume["Encrypted"],
                "Create_time": volume["CreateTime"],
                "Size": volume["Size"],
                "Attached_instance_ids": [
                    attachment["InstanceId"]
                    for attachment in volume.get("Attachments", [])
                ]
            }

            volumes.append(volume_info)

    return volumes