# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, sender authority, urgent requests, and business impact conditions in sequence.

## Possible Strategies
1. Check for service failure (a) using the service-failure-p0-trigger skill
2. If service failure is confirmed, assign P0 immediately
3. If no service failure, evaluate executive sender (e) or urgent request (f)
4. If no executive/urgent request, assess business impact (b), deadline (d), or workaround (c)
5. Default to P3 if none of the conditions apply

## Retrieved Lessons
- Service failure (a) takes precedence over all other conditions (from mx-mx05-h05, mx05-h08-priority-evaluation)
- Executive sender (e) and urgent request (f) conditions override business impact (b) (from mx05-h15-priority-evaluation)
- Deadline (d) and workaround (c) factors are evaluated after service failure (from mx05-h18-priority-determination)

## Execution Checklist
- [ ] Confirm service failure (a) via service-failure-p0-trigger skill
- [ ] If service failure detected: Assign P0 and exit
- [ ] If no service failure: Check if sender is executive (e) or request is urgent (f)
- [ ] If executive/urgent: Assign P0
- [ ] If no executive/urgent: Check business impact (b), deadline (d), or workaround (c)
- [ ] If business impact or deadline: Assign P1
- [ ] If no conditions apply: Assign P3

## Cautions
- Strictly follow condition evaluation order: a > e/f > b/d/c
- Do not assume facts not explicitly stated in the email
- Service failure (a) always triggers P0 regardless of other factors
- Deadline (d) only affects priority if service failure is not present

Current observations and environment feedback always override this skill.