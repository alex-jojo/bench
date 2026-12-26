# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify emails into priority levels (P0-P3) using a structured hierarchy of conditions based on service status, business impact, workaround availability, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence:
1. **P0 Check**: Service failure (a) + business impact (b) + no workaround (c)
2. **P1 Check**: (Business impact (b) + no workaround (c)) OR deadline (d)
3. **P2 Check**: Executive sender (e) OR explicit urgency request (f)
4. **Default P3**: If none of the above conditions are met

## Retrieved Lessons
- **hierarchical-email-priority-evaluation**: Confirms structured hierarchy where P0 > P1 > P2 > P3.
- **priority-evaluation-framework**: Validates sequential evaluation of conditions with explicit urgency (f) triggering P2.
- **MX-mx01-h20**: Urgent request (f) overrides default priority even without service failure or business impact.

## Execution Checklist
1. **Check for P0**: Confirm service failure (a), business impact (b), and no workaround (c) are all true.
2. **Check for P1**: If P0 fails, confirm either (b AND c) or a stated deadline (d).
3. **Check for P2**: If P1 fails, confirm sender is executive (e) or explicit urgency request (f).
4. **Default to P3**: If none of the above conditions are met.

## Cautions
- Ensure explicit urgency requests (f) are prioritized over other factors, even if service is normal.
- Verify deadlines (d) are explicitly stated, not inferred.
- Do not assume executive sender status without explicit role confirmation.

Current observations and environment feedback always override this skill.