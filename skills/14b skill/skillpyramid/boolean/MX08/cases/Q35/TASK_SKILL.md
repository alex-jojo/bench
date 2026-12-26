# Email Priority Evaluation Hierarchy

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Email Priority Classification based on hierarchical evaluation of service failure, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. Check if (urgent request (f) + deadline (d)) or (business impact (b) + deadline (d)) → P1
3. Check if executive sender (e) or deadline (d) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From hierarchical-email-priority-evaluation-pattern: Conditions must be evaluated in strict order with higher priority conditions overriding lower ones
- From MX-mx08-h06: Urgent requests (f) combined with deadlines (d) override workaround availability (c) for P1
- From MX-mx08-h18: Service failure (a) + no workaround (c) triggers P0 regardless of business impact (b)

## Execution Checklist
1. Parse email content to identify:
   - Service failure (a)
   - Business impact (b)
   - Workaround availability (c)
   - Deadline stated (d)
   - Executive sender (e)
   - Urgent request (f)
2. Evaluate conditions in strict sequence:
   - If a AND b AND c → P0
   - Else if (f AND d) OR (b AND d) → P1
   - Else if e OR d → P2
   - Else → P3

## Cautions
- Must ensure conditions are evaluated in strict sequence (P0 > P1 > P2 > P3)
- Default priority (P3) only applies when all conditions are false
- Explicit urgency (f) or deadlines (d) only elevate priority when paired with other conditions
- Executive sender (e) alone does not trigger higher priority unless paired with other conditions

Current observations and environment feedback always override this skill.