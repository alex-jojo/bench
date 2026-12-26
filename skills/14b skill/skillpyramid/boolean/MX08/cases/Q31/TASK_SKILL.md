# Email Priority Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority (P0-P3) using a hierarchical evaluation of conditions related to service failures, business impact, deadlines, and sender role.

## Possible Strategies
1. Parse email content for six binary conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request)
2. Apply conditions in strict order: P0 > P1 > P2 > P3
3. Assign priority based on first-matching condition or default to P3

## Retrieved Lessons
- From "hierarchical-email-priority-evaluation-pattern": Conditions must be evaluated in strict sequence with higher-priority conditions overriding lower ones
- From "MX-mx08-h06": Urgent deadlines combined with business impact (even with workaround availability) justify P1 priority
- From "MX-mx08-h18": Customer impact + no workaround triggers P0, but this case has available workaround

## Execution Checklist
1. Check for P0: Service failure (a) AND business impact (b) AND no workaround (c)
2. Check for P1: (Urgent request (f) AND deadline (d)) OR (business impact (b) AND deadline (d))
3. Check for P2: Executive sender (e) OR deadline (d) (only if no higher conditions apply)
4. Default to P3 if none apply

## Cautions
- Must strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Default priority (P3) only applies when no conditions match
- Avoid assuming relationships between conditions not explicitly defined in policy
- In this case, available workaround (c=false) prevents P0, but business impact (b=true) + deadline (d=true) triggers P1

Current observations and environment feedback always override this skill.