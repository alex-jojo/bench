# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns email priority (P0-P3) based on specific conditions in a fixed order, prioritizing urgency and impact.

## Possible Strategies
Evaluate the email content against the six conditions (a-f) in sequence. The first true condition determines the priority. If none are true, default to P3.

## Retrieved Lessons
- **MX-mx01-priority-determination**: Evaluates conditions in order (a → b → c → d → e → f) and maps to priority levels.

## Execution Checklist
1. **Check for service failure (a)**: The email states "internal processing service has failed" → **True**. Assign **P0**.
2. **Check customer business impact (b)**: The customer confirms "work is proceeding normally" → **False**.
3. **Check no workaround (c)**: "Workaround is available" → **False**.
4. **Check deadline (d)**: "No delivery date agreed" → **False**.
5. **Check executive sender (e)**: Sender is a "Project Specialist" → **False**.
6. **Check urgent request (f)**: "Follow up on usual schedule" → **False**.

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f).
- Deadlines (d) and urgent requests (f) override lower-priority conditions if true.
- Default (P3) applies only when none of the conditions are true.
- Current observations and environment feedback always override this skill.