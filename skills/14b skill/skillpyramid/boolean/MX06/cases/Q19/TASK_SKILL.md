# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency based on explicit factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) using a strict hierarchical evaluation.

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for service failure (a) AND business impact (b) → P0
2. Check for deadline (d) AND urgent request (f) → P1
3. Check for executive sender (e) OR (business impact (b) AND no workaround (c)) OR (deadline (d) AND urgent request (f)) → P2
4. Default to P3 if none apply

## Retrieved Lessons
- From `email-priority-hierarchical-evaluation`: Conditions are evaluated in strict sequence where earlier matches override later ones.
- From `MX-mx06-h07`: Executive sender (e) or urgent request (f) triggers P2 even if deadline (d) is also true.
- From `MX-mx06-h10`: P0 requires service failure (a) AND deadline (d) AND urgent request (f) even if business is unaffected (b = false).

## Execution Checklist
1. Parse email content for the six facts (a-f):
   - a: Service failure reported?
   - b: Customer's business affected?
   - c: No workaround available?
   - d: Deadline explicitly stated?
   - e: Sender is an executive?
   - f: Urgent action explicitly requested?

2. Evaluate conditions in strict order:
   - If (a AND b) → Assign P0
   - Else if (d AND f) → Assign P1
   - Else if (e OR (b AND c) OR (d AND f)) → Assign P2
   - Else → Assign P3

3. Verify:
   - Confirm no higher-priority condition was overlooked
   - Validate against known test cases (e.g., H01-H20)
   - Ensure executive sender (e) and urgent request (f) are correctly interpreted

## Cautions
- Conditions must be evaluated in strict sequence; earlier matches override later ones
- Executive sender (e) and urgent request (f) combinations may influence P2 but do not override P0/P1
- Workaround availability (c) affects the evaluation of business impact (b) for P2
- "Urgent" language in emails must be explicitly mapped to condition f (not just implied urgency)

Current observations and environment feedback always override this skill.