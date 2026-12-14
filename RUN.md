# AI Booking Workflow — local guide

[Back to the project](README.md)

## Try the decision boundary

With Git and Python 3.10 or newer, run these in a terminal. The example uses only the standard library.

```sh
git clone https://github.com/Niyam-Paneru/ai-booking-workflow.git
cd ai-booking-workflow/src
python -m booking_workflow.demo
```

The demo offers **10:00** and **11:00**. Here’s what happens when the caller goes off script.

| Caller’s choice | Result |
| --- | --- |
| Picks 11:00 and confirms 11:00 | Returns `Booking(slot='11:00')` and ends the session |
| Asks for 14:00 | Hands off without a booking |
| Picks 11:00 and confirms 10:00 | Raises a mismatch and stays in confirmation |
| Has no slots to choose from | Hands off |

The calendar would also like a say. Your application supplies availability, handles the handoff and makes the actual reservation.

## How a booking gets made

A session qualifies the request, offers trimmed and deduplicated slot strings, then records the choice. Changing your mind clears the selection. Pass both flags explicitly when adapting provider data. The session requires `eligible` and defaults an omitted `confident` argument to `True`. Use `payload.get("confident")` to route a missing JSON value to handoff. Date parsing and time-zone conversion belong in the integrating app.

[Walk through the demo](src/booking_workflow/demo.py) · [See the workflow diagram](docs/workflow.svg) · [Read the state transitions](docs/state-table.md) · [See the state machine](src/booking_workflow/fsm.py) · [Verification](docs/verification.md)

<details>
<summary>Set up a development environment and run the tests</summary>

From the repository root, run `python -m venv .venv`.

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

**macOS or Linux**

```sh
.venv/bin/python -m pip install -e .
.venv/bin/python -m unittest discover -s tests
```

</details>
