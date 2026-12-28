# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the priority (P0-P3) of an email based on service failures, customer impact, workarounds, deadlines, executive status, and urgent requests.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If no service failure or customer impact, check for no workaround (c). If true, assign P2.
4. If none of the above, check for deadline (d), executive status (e), or urgent request (f). If any are true, assign P0. Otherwise, default to P3.

## Retrieved Lessons
- **Service failure (a)** takes precedence over other conditions. If true, priority is P0 (MX-mx12-h18).
- **Urgent request (f)** overrides other conditions if true (MX-mx12-h20).
- **Customer impact (b)** and **no workaround (c)** are secondary factors (MX-mx12-h07, MX-mx12-h03).
- **Deadline (d)** and **executive status (e)** are evaluated only if earlier conditions are false (MX-mx12-h05, MX-mx12-h07).

## Execution Checklist
- **Check service failure (a):** "Internal processing service has failed" → True → Assign P0.
- **Check customer impact (b):** "Customer's work is unaffected" → False → Skip.
- **Check no workaround (c):** "Workaround is available" → False → Skip.
- **Check deadline (d):** "No agreed delivery date" → False → Skip.
- **Check executive status (e):** "Sender is Project Specialist" → False → Skip.
- **Check urgent request (f):** "This is urgent. Please act immediately..." → True → But a is already true, so P0 remains.

## Cautions
- Always evaluate conditions in order: a → b → c → d → e → f.
- If a is true, no other condition overrides it.
- Conflicting facts (e.g., service failure vs. urgent request) require prioritization based on condition sequence.
- Use environment feedback to resolve ambiguities.