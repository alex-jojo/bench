# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using hierarchical conditions: service failure + business impact + workaround status > deadline + executive + urgent request > default P3.

## Possible Strategies
1. Check for service failure (a) and business impact (b) with no workaround (c) → P0 if all true, P1 if a+b true but c false
2. If a+b+c false, check for deadline (d) with executive (e) or urgent request (f) → P1 if d+e or d+f, P0 if a+d or a+e+f
3. Default to P3 if all conditions false

## Retrieved Lessons
- From *Hierarchical-Email-Priority-Framework*: Ordered condition hierarchy (a+b+c > d+e+f > default) with explicit priority mappings
- From *MX-mx10-h20*: Urgent action indicators ("act immediately", "this is urgent") require pairing with deadline (d) or service failure (a) for P0/P1
- From *MX-mx10-h01*: Default P3 applies when a, b, c are all false regardless of e/f

## Execution Checklist
1. Identify service status (a) - "internal processing service is running normally" → a = false
2. Check business impact (b) - "customer's work is blocked" → b = true
3. Verify workaround availability (c) - "no workaround available" → c = true
4. Check for deadline (d) - "no delivery date or completion deadline" → d = false
5. Confirm sender role (e) - "Project Specialist" ≠ executive → e = false
6. Evaluate urgency request (f) - "This is urgent. Please act immediately" → f = true

7. Apply condition hierarchy:
   - a+b+c: false (a is false) → skip
   - d+e+f: d is false → skip
   - Default: assign P3

## Cautions
- f (urgent request) alone does not escalate priority unless paired with a (service failure) or d (deadline)
- Executive sender (e) only influences priority when paired with d (deadline)
- P3 is reserved for cases where a, b, c, d, e, f are all false or only f is true

Current observations and environment feedback always override this skill.