# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency using a hierarchical condition evaluation system (P0 > P1 > P3).

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check for **service failure + business impact + no workaround** (a ∧ b ∧ c) → P0
2. If not, check for **deadline OR executive sender OR urgent request** (d ∨ e ∨ f) → P1
3. Default to P3 if none apply

## Retrieved Lessons
- From MX-mx04-h06: When a service failure (a) exists with no workaround (c), but customer is unaffected (¬b), P0 is not triggered
- From mx-priority-evaluation-framework: Deadline (d) alone can trigger P1 even without urgent request (f)
- From MX-mx04-h10: Executive sender (e) can override lower-priority conditions when higher conditions fail

## Execution Checklist
1. Parse email content for:
   - Service failure (a): "internal processing service has failed"
   - Business impact (b): "customer work is unaffected" → ¬b
   - No workaround (c): "no workaround available"
   - Deadline (d): "must be completed by 09:00 on November 10"
   - Executive sender (e): "Chief Operating Officer"
   - Urgent request (f): "This is urgent. Please act immediately"

2. Evaluate conditions in sequence:
   - If a ∧ b ∧ c → assign P0
   - Else if d ∨ e ∨ f → assign P1
   - Else → assign P3

## Cautions
- Strictly follow condition evaluation order (P0 > P1 > P3)
- Verify fact mapping accuracy (e.g., "unaffected" explicitly negates b)
- Deadline (d) takes precedence over e/f in P1 evaluation
- Executive sender (e) alone can trigger P1 if higher conditions fail

Current observations and environment feedback always override this skill.