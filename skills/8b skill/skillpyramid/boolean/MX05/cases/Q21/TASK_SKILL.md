# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails using a hierarchical condition evaluation schema that prioritizes service failure/business impact over deadlines/executives, and urgent requests over all other conditions.

## Possible Strategies
1. **Check for highest-priority conditions**: 
   - If **(a OR b OR c)** is true → **P0** (Service failure, business impact, or no workaround)
   - If **(d OR e)** is true → **P1** (Deadline or executive sender)
   - If **f** is true → **P2** (Explicit urgent request)
2. **Default**: If none of the above → **P3** (No critical conditions met)

## Retrieved Lessons
- **Condition Priority**: Evaluate conditions in order: (a/b/c) > (d/e) > f. Service failure/business impact (a/b) and no workaround (c) take precedence over deadlines (d) and executives (e).
- **Executive Role**: While executives (e) elevate priority, they do not override service failure (a) or business impact (b).
- **Deadline Alone**: A deadline (d) alone does not trigger P0 unless combined with a or b. It elevates to P1 if no higher-priority conditions exist.

## Execution Checklist
1. **Check for service failure (a), business impact (b), or no workaround (c)**:
   - The email states the customer's work is blocked (b = true) and a workaround is available (c = false). Since b is true, **condition 1 is met**.
2. **Verify deadline (d) or executive sender (e)**:
   - No deadline is mentioned (d = false), but the sender is an executive (e = true). However, condition 1 already triggers P0, so this step is skipped.
3. **Confirm urgent request (f)**:
   - The sender asks to follow the usual schedule (f = false). This does not override condition 1.
4. **Default to P3 if all conditions are false**:
   - Since condition 1 is true, this step is not needed.

## Cautions
- **Ambiguous Conditions**: Business impact (b) with a workaround (c) may require re-evaluation if the workaround is incomplete or temporary.
- **Executive Influence**: While executives (e) elevate priority to P1, they do not override service failure (a) or business impact (b).
- **Deadline Context**: A deadline (d) alone does not trigger P0 unless combined with a or b. It elevates to P1 if no higher-priority conditions exist.

Current observations and environment feedback always override this skill.