# Priority Assignment Email Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign email priority (P0-P3) by evaluating six conditions in sequence: service failure (a), customer impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f). Assign P0-P2 based on the first true condition; default to P3 if none apply.

## Possible Strategies
1. **Check for service failure (a)**: If true, assign **P0** immediately.
2. **Check for customer impact (b) or no workaround (c)**: If true, assign **P0** (overrides d/e/f).
3. **Check for deadline (d) or executive sender (e)**: If true and prior conditions false, assign **P1**.
4. **Check for urgent request (f)**: If true and prior conditions false, assign **P2**.
5. **Default**: If all conditions false, assign **P3**.

## Retrieved Lessons
- **priority-assignment-conditions**: Conditions are evaluated in strict order (a > b > c > d > e > f). a/b/c always override d/e/f.
- **mx-mx09-h16**: Customer impact (b) with no workaround (c) defaults to P3 only if d/e/f are false. Here, c is true, so P0 applies.
- **mx-mx09-h03**: Urgent requests (f) trigger P2 only if a/b/c/d/e are false. Here, b/c are true, so P0 applies.

## Execution Checklist
- **Check condition a (service failure)**: Email states "internal processing service is running normally" → **false**.
- **Check condition b (customer impact) or c (no workaround)**: "customer's work is blocked" (b = true) and "no workaround available" (c = true) → **true**. Assign **P0**.
- **Verify no conflicting conditions**: No deadline (d = false), sender is not executive (e = false), urgent request (f = true) is irrelevant due to b/c being true.
- **Output**: **P0** (customer impact + no workaround trigger highest priority).

## Cautions
- **Absolute Priority**: b/c override all other conditions (d/e/f). Even with urgent request (f = true), P0 is assigned.
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence. Do not skip to f if b/c are true.
- **Non-Negotiable**: No workaround (c = true) ensures P0 regardless of deadlines or executive involvement.

Current observations and environment feedback always override this skill.