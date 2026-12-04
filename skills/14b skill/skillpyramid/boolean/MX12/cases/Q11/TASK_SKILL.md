# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using structured condition evaluation based on service status, business impact, deadlines, and sender role.

## Possible Strategies
Evaluate conditions sequentially:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true (P0)
2. Verify if deadline (d) and executive sender (e) are true (P1)
3. Confirm if executive sender (e) and urgent request (f) are true (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- mx-email-priority-framework: Conditions must be evaluated in strict sequence (P0 > P1 > P2 > P3)
- MX-mx12-h06: P0 requires a + b + c (service failure, business impact, no workaround)
- mx-email-priority-hierarchy: Urgency requests (f) only elevate priority when paired with executive senders (e)

## Execution Checklist
1. Identify service failure (a) - "internal processing service has failed"
2. Check business impact (b) - "customer has confirmed their work is proceeding normally and is unaffected" → b is false
3. Verify workaround availability (c) - "workaround is available" → c is false
4. Check for deadline (d) - "no delivery date or completion deadline" → d is false
5. Confirm sender role (e) - "Project Specialist" (not executive) → e is false
6. Evaluate urgency request (f) - "This is urgent. Please act immediately" → f is true
7. Apply priority rules:
   - a + b + c → P0 (not applicable)
   - d + e → P1 (not applicable)
   - e + f → P2 (e is false)
   - Default to P3

## Cautions
- Urgency requests (f) alone do not justify higher priority without executive sender (e)
- Deadlines (d) require executive sender (e) to trigger P1
- Always verify all six facts are uniquely used across conditions
- Explicit urgency requests (f) must be paired with executive status (e) for P2

Current observations and environment feedback always override this skill.