from fastapi import FastAPI
from .routers import users, movies, tickets

app = FastAPI(title="Online Ticket Booking - FastAPI + MongoDB")

app.include_router(users.router)
app.include_router(movies.router)
app.include_router(tickets.router)
