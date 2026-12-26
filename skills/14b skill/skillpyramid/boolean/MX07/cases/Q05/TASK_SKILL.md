# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical evaluation of service failures, business impact, deadlines, and executive requests.

## Possible Strategies
Evaluate conditions in strict order:
1. Service failure (a) → P0
2. (Business impact + no workaround) or deadline (d) → P1
3. Executive sender with urgent request (e AND f) → P2
Default → P3

## Retrieved Lessons
- **condition-based-email-priority-assignment**: Confirms service failure (a) triggers P0 regardless of other factors
- **hierarchical-email-priority-rule-system**: Establishes strict evaluation order where higher conditions override lower ones
- **MX-mx07-h15**: Demonstrates executive sender handling when no higher conditions apply

## Execution Checklist
1. **Check for service failure** (a):  
   - If true → Assign **P0** immediately (no further checks needed)

2. **Check for business impact + no workaround** (b AND c) OR deadline (d):  
   - If true → Assign **P1** (only if a is false)

3. **Check for executive sender + urgent request** (e AND f):  
   - If true → Assign **P2** (only if a and previous conditions are false)

4. **Default to P3** if none of the above conditions apply

## Cautions
- Service failure (a) takes precedence over all other conditions
- A deadline (d) alone is sufficient for P1
- Executive sender (e) without urgent request (f) does not trigger P2
- "Workaround available" explicitly negates condition c (no workaround)
- Sender role must be explicitly stated as executive (e)

Current observations and environment feedback always override this skill.