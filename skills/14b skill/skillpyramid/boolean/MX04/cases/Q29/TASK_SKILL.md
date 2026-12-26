# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using predefined conditions about service failures, business impact, workarounds, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if deadline (d), executive sender (e), or urgent request (f) are true → assign P1
3. If none apply, default to P3

## Retrieved Lessons
- When a, b, and c are all true, P0 is required regardless of other factors (MX-mx04-h06)
- Executive sender (e) and deadline (d) together trigger P1 if a/b/c are not all true (mx-priority-evaluation-framework)
- If all conditions are false, default to P3 (priority-evaluation-framework)
- A non-urgent request (¬f) cannot override critical failure conditions (MX-mx04-h02)

## Execution Checklist
1. Check if service failure (a), business impact (b), and no workaround (c) are all true
   - If true → assign P0
2. If not, check if deadline (d), executive sender (e), or urgent request (f) are true
   - If true → assign P1
3. If none of the above conditions are met → assign default P3

## Cautions
- Requires exact fact matching from email content
- Assumes no implicit urgency beyond explicitly stated conditions
- Depends on clear definitions of "deadline" and "workaround"
- Sender role must be explicitly executive (not just manager or specialist)
- A request to "follow usual schedule" explicitly negates urgent request (f)

Current observations and environment feedback always override this skill.