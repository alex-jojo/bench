# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on service failure, customer impact, and urgent requests, following organizational policies.

## Possible Strategies
1. Check if the email reports a service failure (a) and customer impact (b). If both are true, assign **P0**.
2. If no workaround is available (c) and a deadline (d) exists, assign **P1**.
3. If the sender is an executive (e) or explicitly requests urgent action (f), assign **P2**.
4. Default to **P3** if none of the above conditions apply.

## Retrieved Lessons
- **mx-priority-check**: Executive urgency (e/f) triggers P2 if higher conditions (a/b) are false.
- **priority-assessment**: No workaround (c) and deadline (d) conditions influence P1/P0 prioritization.
- **mx-email-priority-check**: Service failure (a) and customer impact (b) are prioritized over urgency (f).

## Execution Checklist
- **Check service failure (a)**: "internal processing service has failed" → **True**.
- **Check customer impact (b)**: "customer has confirmed their work is blocked" → **True**.
- **Check no workaround (c)**: "currently no workaround available" → **True**.
- **Check deadline (d)**: "no agreed delivery date" → **False**.
- **Check executive sender (e)**: "sender is Chief Operating Officer" → **True**.
- **Check urgent request (f)**: "This is urgent. Please act immediately" → **True**.

## Cautions
- **P0 takes precedence**: Service failure (a) and customer impact (b) override executive urgency (e/f).
- **Executive urgency only applies if a/b are false**: In this case, a/b are true, so e/f are irrelevant.
- **Deadline (d) is secondary**: Only overrides if a/b are false and e/f are true.

Current observations and environment feedback always override this skill.