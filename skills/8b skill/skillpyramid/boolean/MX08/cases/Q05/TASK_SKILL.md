# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluates email priority by checking conditions in order: service failure > customer impact > workaround availability > deadline/urgency. Default to P3 if no conditions apply.

## Possible Strategies
1. Check if **a (service failure)** is reported in the email body
2. If not, check if **b (customer impact)** and **c (no workaround)** are both true
3. If not, check if **d (deadline)**, **e (executive sender)**, or **f (urgent request)** are true
4. Default to P3 if all conditions are false

## Retrieved Lessons
- Use standardized condition evaluation workflow from mx-email-priority-evaluation
- Prioritize executive/urgent flags as per evaluate-priority-conditions
- Apply ordered condition checks from mx08-h08-priority-eval

## Execution Checklist
- Check if service failure (a) is explicitly mentioned in the email body
- Verify if customer business is affected (b) and no workaround exists (c)
- Confirm if deadline (d) is stated, sender is executive (e), or urgent request (f) is explicitly asked
- If none of the conditions apply, default to P3

## Cautions
- Service failure (a) always overrides other conditions for P0
- Executive sender (e) only influences priority if earlier conditions are false
- "Follow usual schedule" explicitly negates urgent request (f)

Current observations and environment feedback always override this skill.