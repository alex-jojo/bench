# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating six factual conditions in strict hierarchical order: service failure, business impact, workaround availability, deadline, executive sender, and urgent request.

## Possible Strategies
1. **P0**: Assign if service failure (a) AND business impact (b) are both true.
2. **P1**: Assign if deadline (d) AND urgent request (f) are both true (unless overridden by P0).
3. **P2**: Assign if executive sender (e) is true OR (business impact (b) AND no workaround (c)) OR (deadline (d) AND urgent request (f)) (unless overridden by P0/P1).
4. **P3**: Default priority if none of the above conditions are met.

## Retrieved Lessons
- From **email-priority-hierarchical-evaluation**: Conditions must be evaluated in strict order, with earlier matches overriding later ones. P0 requires both service failure (a) and business impact (b).
- From **MX-mx06-h10**: When service failure (a) is true, deadline (d) is stated, and urgent action is requested (f), P0 is assigned even if business impact (b) is false.
- From **MX-mx06-h07**: Executive sender (e) alone triggers P2, even if deadline (d) is also true.

## Execution Checklist
1. **Check for P0**: Confirm if service failure (a) is true AND business impact (b) is true.
   - In this case: a = true (service failure), b = false (customer unaffected) → P0 not triggered.
2. **Check for P1**: Confirm if deadline (d) is true AND urgent request (f) is true.
   - In this case: d = false (no deadline), f = true (urgent request) → P1 not triggered.
3. **Check for P2**: Confirm if any of the following are true:
   - Executive sender (e) = true (COO is sender)
   - (b = true AND c = true) → b = false, so this fails
   - (d = true AND f = true) → d = false, so this fails
   - In this case: e = true → P2 is triggered.
4. **Default to P3**: Only if all conditions above are false.

## Cautions
- Always evaluate conditions in strict order (P0 > P1 > P2 > P3). Earlier matches override later ones.
- Do not assume missing facts (e.g., no deadline unless explicitly stated).
- Executive sender (e) alone can trigger P2 even without a deadline or business impact.
- Urgent request (f) without a deadline (d) does not trigger P1.

Current observations and environment feedback always override this skill.