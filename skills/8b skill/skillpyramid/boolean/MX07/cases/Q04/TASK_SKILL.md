# Email Priority Assessor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on organizational policy conditions: urgent requests, service failures, business impact, deadlines, and sender role.

## Possible Strategies
1. Check for explicit urgent request indicators (fact f)
2. Evaluate service failure (a) and business impact (b) if f is absent
3. Check for deadline (d) if previous conditions are false
4. Default to P3 if no conditions are met

## Retrieved Lessons
- **detect-explicit-urgent-request**: Explicit urgent request wording ("urgent", "immediately", "act now") triggers P0
- **mx-mx07-h09**: Explicit urgent request (f) always overrides other conditions
- **mx07-h05-priority**: Business impact (b) and deadlines (d) are evaluated only when f is false

## Execution Checklist
- Check if email contains explicit urgent request wording (e.g., "urgent", "immediately", "act now") → **This email contains "This is urgent. Please act immediately..."** (fact f = true)
- If f = true → Assign **P0** immediately
- If f = false, check service failure (a) → "internal processing service has failed" (fact a = true)
- If a = true → Assign **P0**
- If a = false, check business impact (b) → "customer's work is blocked" (fact b = true)
- If b = true → Assign **P1**
- If b = false, check deadline (d) → "no agreed delivery date" (fact d = false)
- If d = true → Assign **P2**
- If all false → Default to **P3**

## Cautions
- Explicit urgent request (f) always overrides other conditions
- Service failure (a) and business impact (b) are evaluated only when f is false
- Deadline (d) only affects priority when f, a, and b are false
- Executive sender (e) is not explicitly checked in this instance but would override all conditions if present

Current observations and environment feedback always override this skill.