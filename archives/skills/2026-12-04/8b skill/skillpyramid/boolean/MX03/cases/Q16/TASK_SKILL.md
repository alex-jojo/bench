# Email Priority Assessment Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating service failure, customer impact, urgency, and sender authority according to organizational policy.

## Possible Strategies
1. Evaluate conditions in sequence: 
   - First check if service failure (a) or customer impact (b) with no workaround (c) 
   - Then check for deadline (d) or executive sender (e) with urgent request (f)
   - Finally, default to P3 if no conditions apply

2. Prioritize based on condition order:
   - P0 for service failure (a) or deadline (d) with urgent request (f)
   - P1 for customer impact (b) with no workaround (c)
   - P2 for executive sender (e) with urgent request (f)
   - P3 as default when all conditions are false

## Retrieved Lessons
- **Condition 1**: `(a AND b) OR c` triggers P1 when service issues affect customers or no workaround exists
- **Condition 2**: `(d AND f) OR (a AND c)` elevates to P0 with deadlines or service failure + no workaround
- **Condition 3**: `(e AND f) OR (a AND b)` assigns P2 for executive urgency or service impact
- **Default**: P3 when all conditions (a, b, c, d, e, f) are false

## Execution Checklist
- **Check Condition 1**: Is there a service failure (a) or customer impact (b) with no workaround (c)? 
  - If true → Assign P1
- **Check Condition 2**: Is there a deadline (d) with urgent request (f) or service failure (a) with no workaround (c)? 
  - If true → Assign P0
- **Check Condition 3**: Is there an executive sender (e) with urgent request (f) or service failure (a) with customer impact (b)? 
  - If true → Assign P2
- **Default**: If all conditions are false → Assign P3

## Cautions
- Explicit urgency (f) only triggers P2 if all prior conditions are false
- Executive sender (e) only affects priority if deadline (d) is absent
- Always verify condition order: service issues > deadlines > executive requests
- The presence of "urgent" language in the email (f) does not override condition order

Current observations and environment feedback always override this skill.