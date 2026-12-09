from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()

VALID_PRIORITIES = {"high", "low", "medium"}
tickets = []


class TicketCreate(BaseModel):
    student_id: str
    issue: str
    priority: str


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    return JSONResponse(status_code=400, content={"error": "invalid ticket input"})


@app.get("/health")
def health():
    return {"status": "OK"}


@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    if (
        not ticket.student_id.strip()
        or not ticket.issue.strip()
        or ticket.priority not in VALID_PRIORITIES
    ):
        return JSONResponse(status_code=400, content={"error": "invalid ticket input"})

    new_ticket = {
        "ticket_id": len(tickets) + 1,
        "student_id": ticket.student_id.strip(),
        "issue": ticket.issue.strip(),
        "priority": ticket.priority,
        "status": "open",
    }
    tickets.append(new_ticket)
    return new_ticket


@app.get("/tickets")
def get_tickets():
    return {"total": len(tickets), "tickets": tickets}
