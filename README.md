# AI Booking Workflow

**“Eleven works”** picks a time. **“Yes, book eleven”** confirms it. A booking assistant needs to know the difference.

This Python state machine follows a booking conversation from offered times to a confirmed choice. Your app supplies the available times and writes the reservation.

<a name="try-the-decision-boundary"></a>

**[Try the four booking scenarios](RUN.md#try-the-decision-boundary)** · [See the state diagram](docs/workflow.svg)

| The caller… | The workflow… |
| --- | --- |
| Picks eleven and confirms eleven | Returns the booking |
| Picks eleven and confirms ten | Flags the mismatch and waits |
| Asks for a time that was never offered | Hands off |

## A tiny bug with real consequences

In Python, `bool("false")` is `True`. An integration that sent a string could accidentally let a caller through. The [qualification check](src/booking_workflow/guardrails.py) now requires actual Boolean values. [See the regression tests](tests/test_qualification_inputs.py).

[Follow a conversation through the states](docs/state-table.md)
