# Email Priority Evaluation Strategy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority (P0-P3) of an email by sequentially evaluating conditions for service failures, deadlines, urgency requests, business impact, and workarounds, following a predefined hierarchical order.

## Possible Strategies
Apply sequential condition checks in the following order:
1. Check for explicit urgency (f) combined with deadline (d) → P0
2. Check for service failure (a), business impact (b), no workaround (c), and deadline (d) → P0
3. Check for executive sender (e), deadline (d), or explicit urgency (f) → P1
4. Check for business impact (b) and no workaround (c) → P1
5. Check for explicit urgency (f) → P0
6. Check for no workaround (c) and deadline (d) → P1
7. Check for business impact (b) → P1
8. Default to P3 if none apply

## Retrieved Lessons
- From **email-priority-hierarchy-evaluation**: Sequential evaluation of conditions with strict precedence rules (P0 > P1 > P3)
- From **priority-evaluation-framework**: Hierarchical priority mapping logic where explicit urgency (f) overrides lower conditions
- From **MX-mx07-h16**: Combination of deadline (d) and explicit urgency (f) triggers P0 even with a workaround

## Execution Checklist
1. Parse email content to identify:
   - Service failure (a)
   - Business impact (b)
   - No workaround (c)
   - Deadline stated (d)
   - Executive sender (e)
   - Explicit urgency request (f)

2. Apply conditions in strict sequence:
   - If **f (explicit urgency)** and **d (deadline)** are both true → assign **P0**
   - If **a (service failure)**, **b (business impact)**, **c (no workaround)**, and **d (deadline)** are all true → assign **P0**
   - If **e (executive sender)**, **d (deadline)**, or **f (urgent request)** is true → assign **P1**
   - If **b (business impact)** and **c (no workaround)** are true → assign **P1**
   - If **f (explicit urgency)** is true → assign **P0**
   - If **c (no workaround)** and **d (deadline)** are true → assign **P1**
   - If **b (business impact)** is true → assign **P1**
   - Default to **P3** if none apply

3. Verify that the assigned priority matches the first condition in the sequence that evaluates to true, with higher-priority conditions overriding lower ones.

## Cautions
- Conditions must be evaluated in strict sequence (1–8)
- Explicit urgency (f) overrides lower-priority conditions unless explicitly constrained by sender directives
- Deadlines (d) are always counted but may be overridden by higher conditions
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d)
- The presence of a workaround (¬c) does not negate urgency (f) if combined with a deadline (d)

Current observations and environment feedback always override this skill.