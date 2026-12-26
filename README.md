# Scheduled Duration Check

An offline check for a planner or calendar that accepts a fixed duration and saves start/end timestamps. It compares elapsed time on the UTC timeline, not the hours shown on a wall clock. Use the user's requested minutes and the timestamps read back from storage or the API.

    python duration-check.py --start 2027-03-14T06:30Z --end 2027-03-14T07:30Z --minutes 120
    python -m unittest -v

The example flags 60 observed minutes and reports **08:30 UTC** as the expected end. In the autumn counterpart, 05:30–07:30 UTC is 120 minutes; a 60-minute block should end at **06:30 UTC**. To check a repeated local hour, supply the actual offset at each endpoint (e.g. 01:30-04:00 and 01:30-05:00 on November 7, 2027 in New York).

Requires Python 3.9+; no dependencies, network calls or file uploads. Exit codes: 0 matches, 1 differs, 2 invalid input. Include Z or a known numeric offset. The tool does not pick an occurrence of an ambiguous local time, verify a named time zone's rules, or infer the intended duration of an event specified by a local end time.

Tests cover synthetic intervals based on the evidence in [Timebox #553](https://github.com/crimsoncaius/timebox/issues/553), including both corrected controls. This is a reusable regression oracle, not a test of the Timebox Assistant or a patch to it.
