# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency based on organizational policy using a hierarchical condition evaluation system.

## Possible Strategies
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c) → assign P0
2. Check for P1: Deadline (d) or executive sender (e) → assign P1
3. Check for P2: Urgent request (f) → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From "email-priority-evaluation-hierarchy": Hierarchical evaluation stops at the first true condition (P0 > P1 > P2 > P3)
- From "MX-mx09-h08": When a is false, deadline (d) triggers P2 even with business impact and no workaround
- From "MX-mx09-h02": Deadline (d) with no urgent request (¬f) triggers P1 regardless of business impact

## Execution Checklist
1. Extract facts from email content:
   - a = service failure reported
   - b = customer business affected
   - c = no workaround available
   - d = explicit deadline stated
   - e = sender is executive
   - f = explicit urgent action request

2. Apply condition hierarchy:
   - If a AND b AND c → P0
   - Else if d OR e → P1
   - Else if f → P2
   - Else → P3

3. Verify:
   - Ensure no higher-priority condition was overlooked
   - Confirm explicit urgency requests (f) do not override higher conditions
   - Validate deadlines (d) are explicitly stated in email

## Cautions
- Requires accurate fact extraction from email content
- Executive role (e) determination may need clarification
- Assumes clear boundaries between condition categories
- Explicit "follow usual schedule" requests negate f (urgent request)

Current observations and environment feedback always override this skill.