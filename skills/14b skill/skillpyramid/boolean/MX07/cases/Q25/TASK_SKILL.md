# Email Priority Assignment Condition Check

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) by evaluating service failure, business impact, deadlines, and urgency requests in sequence according to organizational policy.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for service failure (a) → P0
2. Check for (business impact + no workaround) or deadline (d) → P1
3. Check for executive sender + urgent request (e AND f) → P2
4. Default to P3 if no conditions apply

## Retrieved Lessons
- From `condition-based-email-priority-assignment`: Service failure (a) takes precedence over all other conditions
- From `hierarchical-email-priority-rule-system`: Deadline (d) alone is sufficient for P1, but only if no higher-priority condition applies
- From `MX-mx07-h04`: Deadline + no workaround (d AND c) triggers P1 only when a is false
- From `MX-mx07-h08`: Business impact (b) + deadline (d) triggers P1 only when a and f are false
- From `MX-mx07-h13`: Deadline (d) + urgent request (f) triggers P0

## Execution Checklist
1. **Identify service failure (a)**: Look for "service failure" or "service has failed" in email content
2. **If a is true**: Assign P0 and stop evaluation
3. **If a is false**: Check for:
   - (Business impact (b) AND no workaround (c)) OR 
   - Deadline (d) is specified
4. **If condition 2 is true**: Assign P1 and stop evaluation
5. **If condition 2 is false**: Check for:
   - Executive sender (e) AND 
   - Urgent request (f)
6. **If condition 3 is true**: Assign P2 and stop evaluation
7. **Default**: Assign P3

## Cautions
- Service failure (a) always overrides other conditions
- Deadline (d) is counted regardless of proximity to current date
- Executive status (e) is determined by explicit role designation in email headers
- Urgency request (f) must be explicit (e.g., "urgent", "immediate action required")
- Do not assume sender role from email content - use header information

Current observations and environment feedback always override this skill.