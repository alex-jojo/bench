# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority (P0, P1, P2, P3) based on email content using a structured decision framework that evaluates service failure, customer impact, deadlines, executive urgency, and urgent requests.

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. If no service failure, check if customer impact (b) and no workaround (c) are both true. If yes, assign P1.
3. If neither a nor (b AND c), check for deadline (d), executive sender (e), or urgent request (f). If any are true, assign P2.
4. If all conditions fail, default to P3.

## Retrieved Lessons
- Prioritize service failures (a) as P0 regardless of other factors.
- Combine customer impact (b) with no workaround (c) for P1.
- Use deadline (d), executive sender (e), or urgent request (f) for P2.
- Default to P3 when none of the above conditions apply.

## Execution Checklist
- **Check service failure (a):** The email states "internal processing service is running normally" → **false**.
- **Check customer impact (b) and no workaround (c):** Customer work is unaffected (b = false), but no workaround exists (c = true). Since (b AND c) is false, move to next condition.
- **Check deadline (d), executive sender (e), or urgent request (f):** No deadline mentioned (d = false), sender is a Project Specialist (e = false), and no urgent request (f = false). All false.
- **Default to P3:** No conditions met, so assign **P3**.

## Cautions
- Conditions must be evaluated in strict order (a → b+c → d/e/f).
- Ensure all six facts (a-f) are uniquely mapped across conditions.
- Default to P3 only when all conditions fail.
- Avoid overriding service failure (a) or customer impact (b) when they trigger higher conditions.

Current observations and environment feedback always override this skill.