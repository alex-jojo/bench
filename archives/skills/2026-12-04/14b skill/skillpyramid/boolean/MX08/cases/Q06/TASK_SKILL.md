# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of service failures, business impact, workaround availability, deadlines, sender role, and explicit urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. Check for deadlines (d) or executive sender (e) or urgent request (f) → assign P1/P2 based on sub-conditions
3. Check if business impact (b) and no workaround (c) are true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From email-priority-evaluation-framework: P0 requires all three conditions (a, b, c) to be true. Deadlines (d) and executive senders (e) influence P1/P2 but cannot override P0.
- From MX-mx08-h20: Service failure (a) + business impact (b) + no workaround (c) = P0. In this case, business impact is false.
- From MX-mx08-h05: If a and b are false, even with d and f, priority defaults to P3.

## Execution Checklist
1. Confirm service failure (a) is true: "internal processing service has failed"
2. Check business impact (b): "customer has confirmed their work is proceeding normally and is unaffected" → b = false
3. Verify no workaround (c): "no workaround available for this request" → c = true
4. Check for deadline (d): "We have not agreed on a delivery date or completion deadline" → d = false
5. Confirm sender is not executive (e): "Project Specialist" role → e = false
6. Check for urgent request (f): "follow up on the usual schedule" → f = false
7. Since a=true, b=false, c=true, none of the P0 conditions apply
8. No deadlines (d), executive sender (e), or urgent request (f) → skip P1/P2 conditions
9. Check if b=true and c=true → b=false → skip P2 condition
10. Default to P3 as no conditions apply

## Cautions
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- P0 takes precedence over all other conditions
- P3 is only used when no higher conditions apply
- Executive sender (e) and urgency (f) influence P1/P2 but cannot override P0
- Business impact (b) must be true for P0 or P2 conditions to apply

Current observations and environment feedback always override this skill.