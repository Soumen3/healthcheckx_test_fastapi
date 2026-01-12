import psycopg2
from healthcheckx.result import CheckResult, HealthStatus

def db_check():
    try:
        conn = psycopg2.connect(
            dbname="mydb",
            user="postgres",
            password="password",
            host="localhost",
            connect_timeout=3
        )
        cur = conn.cursor()
        cur.execute("SELECT 1")
        conn.close()

        return CheckResult(
            name="database",
            status=HealthStatus.healthy
        )
    except Exception as e:
        return CheckResult(
            name="database",
            status=HealthStatus.unhealthy,
            message=str(e)
        )
