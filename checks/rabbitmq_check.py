import pika
from healthcheckx.result import CheckResult, HealthStatus

def rabbitmq_check():
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters("localhost")
        )
        connection.close()
        return CheckResult(
            name="rabbitmq",
            status=HealthStatus.healthy
        )
    except Exception as e:
        return CheckResult(
            name="rabbitmq",
            status=HealthStatus.unhealthy,
            message=str(e)
        )
