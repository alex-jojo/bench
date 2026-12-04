# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for P0 (service failure + business impact + no workaround)
2. Check for P1 (business impact OR no workaround OR deadline)
3. Check for P2 (deadline OR executive sender OR urgent request)
4. Default to P3 if none apply

## Retrieved Lessons
- When service failure (a) is false but business impact (b) and deadline (d) are true, prioritize P1 (MX-mx04-h09)
- Executive sender (e) triggers P2 only if no higher conditions are met (hierarchical-email-priority-evaluation)
- Deadlines (d) alone do not override business impact (b) or workaround status (c) (MX-mx04-h17)

## Execution Checklist
1. Verify service failure status (a) - false in this case
2. Check if business impact (b) is true (customer work blocked) ✅
3. Confirm workaround availability (c) - true (workaround exists)
4. Check for deadline (d) - true (10/10 09:00) ✅
5. Evaluate sender role (e) - true (executive)
6. Check for urgent request (f) - false (follow usual schedule)

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Executive sender (e) only affects priority if no higher conditions are met
- Deadlines (d) alone do not guarantee higher priority without business impact (b) or urgency (f)

Current observations and environment feedback always override this skill.