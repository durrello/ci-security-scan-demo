# Triage routine for new findings

1. Read only HIGH and CRITICAL first. Ignore the rest until the first batch is done.
2. For each finding ask: is the code reachable, is the input controlled by a user, is a fix available?
3. Pick one outcome per finding:
   - Fix now: a version bump or a one line change.
   - Defer with a date: write an issue with an owner and a review date.
   - Accept: dismiss the alert with a written reason.
4. After two clean weeks, switch `exit-code` from "0" to "1" so new HIGH or CRITICAL findings fail the build.

Do not turn on enforcement on day one. A pipeline that fails on 40 old findings gets switched off.
