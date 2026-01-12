from fastapi import FastAPI
from healthcheckx import Health, FastAPIAdapter


app = FastAPI()

health = (
    Health()
    .redis_check("redis://localhost:6379")
    .rabbitmq_check("amqp://guest:guest@localhost:5672/")
    .postgresql_check("postgresql://user:pass@localhost/db")
)

app.add_api_route("/health", FastAPIAdapter(health).endpoint)
