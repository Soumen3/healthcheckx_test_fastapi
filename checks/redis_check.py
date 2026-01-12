import redis
from healthcheckx.result import CheckResult, HealthStatus

redis_client = redis.Redis(host="localhost", port=6379)

def redis_check():
    try:
        redis_client.ping()
        return CheckResult(
            name="redis",
            status=HealthStatus.healthy
        )
    except Exception as e:
        return CheckResult(
            name="redis",
            status=HealthStatus.unhealthy,
            message=str(e)
        )
