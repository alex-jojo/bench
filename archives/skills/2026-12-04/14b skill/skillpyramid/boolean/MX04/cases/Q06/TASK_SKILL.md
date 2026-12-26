# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact OR no workaround OR deadline)
3. Check for P2 (executive sender OR urgent request)
4. Default to P3 if no conditions are met

## Retrieved Lessons
- From *hierarchical-email-priority-evaluation*: Conditions must be evaluated in strict hierarchical order with higher conditions overriding lower ones
- From *email-priority-determination*: P1 is assigned when business impact, no workaround, or deadline is present
- From *MX-mx04-h09*: When service failure exists but customer is unaffected, priority depends on workaround availability and deadline presence

## Execution Checklist
1. Confirm if service failure (a) is reported
2. Check if customer business is affected (b)
3. Verify if no workaround is available (c)
4. Check for stated deadline (d)
5. Confirm if sender is executive (e)
6. Check for explicit urgent request (f)
7. Apply hierarchical evaluation:
   - If a AND b AND c → P0
   - Else if b OR c OR d → P1
   - Else if e OR f → P2
   - Else → P3

## Cautions
- Always evaluate conditions in strict order (P0 > P1 > P2 > P3)
- Default P3 only applies when no conditions (a-f) are met
- A stated deadline (d) alone does not guarantee P1 without business impact (b) or no workaround (c)
- Executive sender (e) or urgent request (f) only trigger P2 if no higher conditions are met

Current observations and environment feedback always override this skill.