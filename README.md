# AI Booking Workflow

**“Eleven works.”** Great. **“So that’s ten, confirmed?”** This is how a calendar ends up with trust issues.

This Python state machine follows a booking conversation from offered times to a confirmed choice. Your app supplies the available times and writes the reservation.

<a name="try-the-decision-boundary"></a>

**[Try the four booking scenarios](RUN.md#try-the-decision-boundary)** · [See the state diagram](docs/workflow.svg)

| The caller… | The workflow… |
| --- | --- |
| Picks eleven and confirms eleven | Returns the booking |
| Picks eleven and confirms ten | Flags the mismatch and waits |
| Asks for a time that was never offered | Hands off |

[Follow a conversation through the states](docs/state-table.md)
