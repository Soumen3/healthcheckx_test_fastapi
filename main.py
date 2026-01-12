from fastapi import FastAPI
from healthcheckx.core import Health
from healthcheckx.adapters.fastapi import FastAPIHealth

from checks.redis_check import redis_check
from checks.rabbitmq_check import rabbitmq_check
from checks.db_check import db_check

app = FastAPI()

health = Health()
health.register(redis_check)
health.register(rabbitmq_check)
health.register(db_check)

app.add_api_route("/health", FastAPIHealth(health).endpoint)
