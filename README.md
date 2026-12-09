# AI Booking Workflow

**Assistant:** I have 10 AM or 11 AM.  
**Caller:** How about 2 PM?  
**Assistant:** You're booked!  
**Calendar:** Sorry, who?

I built this Python state machine to keep that conversation honest. It creates a booking value only when the caller confirms a time the workflow actually offered. No creative interpretation of the calendar.

## Try the decision boundary

Requires **Python 3.10+**, with no runtime dependencies or credentials. The demo supplies a short list of synthetic slots and exercises success, handoff, and rejected confirmation.

```sh
git clone https://github.com/Niyam-Paneru/ai-booking-workflow.git
cd ai-booking-workflow
python -m venv .venv
```

**Windows PowerShell** (no environment activation required):

```powershell
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m booking_workflow.demo
.\.venv\Scripts\python.exe -m unittest discover -s tests
```

**macOS / Linux:**

```sh
.venv/bin/python -m pip install -e .
.venv/bin/python -m booking_workflow.demo
.venv/bin/python -m unittest discover -s tests
```

Actual output from the [demo](src/booking_workflow/demo.py):

```text
Offered: 10:00, 11:00
Exact confirmation: Booking(slot='11:00'); state=end
Choose unoffered 14:00: handoff
Mismatched confirmation: confirmation_does_not_match_selected_slot; state=confirm
Empty availability: handoff
Synthetic slots only. No calendar was contacted or changed.
```

## The calendar gets the last word

The normal sequence is **greeting → qualification → offer → confirmation → end**.

| Caller or system does this | What the state machine does |
| --- | --- |
| No availability supplied | Handoff; no invented appointment |
| Caller-supplied eligibility or confidence flag is false | Handoff |
| Caller selects an unoffered time | Handoff; don't invent availability |
| Caller selects an offered time, then changes their mind | Clear selection and return to offered slots |
| Confirmation differs from selected time | `ValueError`; stay in confirmation, no booking |
| Caller confirms the selected, offered time | Create a Python booking value |

There is only one path that creates a booking value: selecting and confirming a time that was actually offered. Here's the whole decision in one picture; the table above covers the awkward details.

```mermaid
flowchart TB
    G["Greeting"] --> Q{"Eligible and confident?"}
    Q -- No --> H["Handoff; no booking"]
    Q -- Yes --> O["Offer supplied slots"]
    O -- "No slots or unoffered choice" --> H
    O -- "Select offered slot" --> C{"Confirm selected time?"}
    C -- "Exact match" --> B["Create booking value"]
    C -- "Change slot" --> O
    C -- "Mismatch" --> X["Error; no booking"]
```

The code is split across [state transitions](src/booking_workflow/fsm.py), [availability cleanup](src/booking_workflow/availability.py), and [guardrails](src/booking_workflow/guardrails.py). Read the [state table](docs/state-table.md), [full state diagram](docs/workflow.svg), and [behavior tests](tests/test_fsm.py) for exact transitions and rejection cases.

## Important: “booking value” ≠ “calendar booking”

There is **no live calendar, provider SDK, database-backed reservation, final stale-slot revalidation, or external booking write** in this repository. It's a tested state machine, not a deployed receptionist.

Slots are opaque strings supplied by the calling application. The module trims and deduplicates them; it does not prove their provider origin, parse dates/time zones, or assess qualification itself. `eligible` and `confident` are boolean inputs. `HANDOFF` is a state for your application to handle, not an automatic transfer to a person.

A real booking integration would need fresh availability and a safely verified write. A Python object is not a dentist's schedule, no matter how enthusiastic the chatbot sounds. [Provenance](PROVENANCE.md) · [verification](docs/verification.md).
