"""Synthetic booking decisions: python -m booking_workflow.demo."""

from . import BookingSession


def prepared_session(slots: list[str]) -> BookingSession:
    session = BookingSession()
    session.begin()
    session.qualify(eligible=True, confident=True)
    session.offer(slots)
    return session


def main() -> None:
    session = prepared_session([" 10:00 ", "10:00", "11:00", ""])
    print(f"Offered: {', '.join(session.offered_slots)}")
    session.choose("11:00")
    booking = session.confirm("11:00")
    print(f"Exact confirmation: {booking!r}; state={session.state.value}")

    session = prepared_session(["10:00", "11:00"])
    print(f"Choose unoffered 14:00: {session.choose('14:00').value}")

    session = prepared_session(["10:00", "11:00"])
    session.choose("11:00")
    try:
        session.confirm("10:00")
    except ValueError as error:
        print(f"Mismatched confirmation: {error}; state={session.state.value}")

    session = prepared_session([])
    print(f"Empty availability: {session.state.value}")
    print("Synthetic slots only. No calendar was contacted or changed.")


if __name__ == "__main__":
    main()
