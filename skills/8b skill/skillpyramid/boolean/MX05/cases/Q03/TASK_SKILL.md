# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, executive sender, urgent request, and other organizational policy conditions.

## Possible Strategies
1. Check for service failure (a) using the service-failure-p0-trigger skill
2. If service failure is confirmed, assign P0 immediately
3. If no service failure, evaluate executive sender (e) and urgent request (f)
4. Check for business impact (b), deadlines (d), and workaround availability (c)
5. Default to P3 if no conditions apply

## Retrieved Lessons
- Service failure (a) triggers P0 immediately (mx-mx05-h16, mx-priority-evaluator)
- Executive sender (e) and urgent request (f) conditions are evaluated after service failure (mx05-h08-priority-evaluation)
- Deadline (d) and business impact (b) conditions are secondary to service failure (mx05-h15-priority-evaluation)
- No workaround (c) and customer impact (b) can elevate priority but only when service failure is false (mx-priority-evaluator)

## Execution Checklist
1. Confirm service failure (a) via service-failure-p0-trigger skill
   - If true → Assign P0
2. If no service failure:
   - Check if sender is executive (e) and request urgent action (f) → Assign P0
   - Check for deadline (d) or business impact (b) → Assign P1
   - Check for no workaround (c) → Assign P1
   - Default to P3 if none apply

## Cautions
- Service failure (a) always overrides other conditions
- Deadline (d) and business impact (b) only elevate priority when service failure is false
- Executive sender (e) and urgent request (f) must be explicitly stated
- Default to P3 only when all conditions (a-f) are false

Current observations and environment feedback always override this skill.