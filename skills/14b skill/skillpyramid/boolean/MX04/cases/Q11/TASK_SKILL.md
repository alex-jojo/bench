# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assign priority (P0-P3) to emails using a strict hierarchical evaluation of service failure, business impact, deadlines, and sender urgency.

## Possible Strategies
Evaluate conditions in strict hierarchical order:
1. Check for P0: Service failure (a) + business impact (b) + no workaround (c)
2. Check for P1: Business impact (b) OR no workaround (c) OR deadline (d)
3. Check for P2: Executive sender (e) OR urgent request (f)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Service failure + urgency = P0, deadlines/executives = P2
- **email-priority-determination**: Hierarchical evaluation of service failure, business impact, deadlines, and sender urgency
- **MX-mx04-h17**: Workaround availability affects P1 assignment
- **MX-mx04-h10**: Urgent requests trigger higher priority even with service failure

## Execution Checklist
1. **Identify service failure** (a): Check if email reports a service failure
2. **Check for urgent request** (f): Look for explicit urgent action requests
3. **Evaluate business impact** (b): Confirm if customer's work is affected
4. **Confirm workaround availability** (c): Verify if workaround exists
5. **Check for deadline** (d): Identify any stated deadline
6. **Verify sender role** (e): Determine if sender is an executive

## Cautions
- Ensure conditions are evaluated in strict order (P0 > P1 > P2 > P3)
- Avoid conflating deadline proximity with urgency
- Validate sender role explicitly (e.g., "Project Specialist" may not be an executive)
- Default to P3 only when no conditions (a-f) are met

Current observations and environment feedback always override this skill.