from src.aws_client import get_ce_client


def audit_ce(region):
    ce_client = get_ce_client()
    instances = []

    response = ce_client.get_cost_and_usage(
    TimePeriod={
        "Start": "2026-10-01",
        "End": "2026-11-01"
    },
    Granularity="MONTHLY",
    Metrics=["UnblendedCost"],
    GroupBy=[
        {"Type": "DIMENSION", "Key": "SERVICE"},
        {"Type": "TAG", "Key": "Environment"}
        ]
    )
    for time in response["ResultsByTime"]:
        for group in time.get("Groups", []):
            environment_tag = group["Keys"][1]
            environment = environment_tag.split("$")[1]
            instance_info = {
                "service": group["Keys"][0],
                "environment": environment,
                "start_date": time["TimePeriod"]["Start"],
                "end_date": time["TimePeriod"]["End"],
                "unblended_cost": group["Metrics"]["UnblendedCost"]["Amount"],
                "currency": group["Metrics"]["UnblendedCost"]["Unit"],
                "estimated": time["Estimated"]
            }

            instances.append(instance_info)

    return instances