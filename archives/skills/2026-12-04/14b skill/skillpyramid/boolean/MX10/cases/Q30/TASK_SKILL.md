# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) using a hierarchical evaluation of service failures, business impact, deadlines, and executive urgency markers.

## Possible Strategies
Evaluate conditions in this order:
1. Service failure + business impact + no workaround (a+b+c) → P0 if all true, P1 if a+b true but c false
2. Deadline + executive sender/urgent request (d+e/f) → P1 if d+e or d+f, P0 if a+d or a+e+f
3. Default to P3 if all conditions false

## Retrieved Lessons
- From *Hierarchical-Email-Priority-Framework*: Condition hierarchy (a+b+c > d+e+f > P3) with explicit priority mappings
- From *MX-mx10-h20*: Deadline interpretation (delivery by 09:00 on 11/10 counts as d=true) and executive urgency markers (e=true when sender is COO)
- From *MX-mx10-h06*: Service failure + business impact (a+b) triggers P0 regardless of workaround status (c)

## Execution Checklist
1. Parse email for six binary facts:
   - a: Service failure (confirmed in email)
   - b: Customer business affected (confirmed in email)
   - c: No workaround available (confirmed in email)
   - d: Deadline stated (confirmed: delivery by 09:00 on 11/10)
   - e: Executive sender (confirmed: COO)
   - f: Urgent action requested (confirmed: "This is urgent. Please act immediately")

2. Evaluate conditions in order:
   - If a, b, and c are all true → Assign **P0**
   - If a and b are true but c is false → Assign **P1**
   - If d is true and paired with e or f → Assign **P1**
   - If all conditions are false → Assign **P3**

3. Final decision:
   - This email has a=true (service failure), b=true (business impact), c=true (no workaround), d=true (deadline), e=true (executive), f=true (urgent request)
   - Condition 1 (a+b+c) is true → Assign **P0**

## Cautions
- Always evaluate conditions in strict order (a+b+c first)
- Deadline (d) only affects priority if a+b+c are false
- Executive role (e) and urgent request (f) do not override condition 1 unless a is also true
- P3 is reserved only for emails where a, b, c, d, e, f are all false

Current observations and environment feedback always override this skill.