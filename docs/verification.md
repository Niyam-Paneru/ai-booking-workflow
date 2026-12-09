# Verification

Run from the repository root after the [README setup](../README.md#try-the-decision-boundary).

## Compile, behavior tests, and demo

Use the installed virtual environment. These checks exercise the same source and behavior suite as [CircleCI](../.circleci/config.yml).

**macOS / Linux:**

```sh
.venv/bin/python -m compileall -q src
.venv/bin/python -m unittest discover -s tests
.venv/bin/python -m booking_workflow.demo
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\python.exe -m compileall -q src
.\.venv\Scripts\python.exe -m unittest discover -s tests
.\.venv\Scripts\python.exe -m booking_workflow.demo
```

The behavior suite checks the public contract around:

- slot cleanup without invented availability;
- handoff for ineligible or uncertain qualification;
- handoff for empty availability or an unoffered choice;
- exact selected-slot confirmation before a `Booking` value is created;
- changing a selection without carrying the old confirmation forward;
- invalid state transitions.

The deterministic demo prints a successful `Booking` value, an unoffered-slot handoff, a rejected mismatched confirmation, and an empty-availability handoff. These are synthetic in-memory results; no provider integration or calendar write is tested.

CircleCI also runs that demo and verifies that the public documentation/proof files expected by the repository remain present.
