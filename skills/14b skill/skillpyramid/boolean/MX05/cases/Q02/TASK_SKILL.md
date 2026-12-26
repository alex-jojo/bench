# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict sequence of condition checks defined by organizational policy.

## Possible Strategies
Evaluate conditions in strict order:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if (deadline (d) AND executive sender (e)) OR (deadline (d) AND urgent request (f)) → assign P1
3. If not, check if urgent request (f) is true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- From Priority-Evaluation-By-Condition-Order: Conditions must be evaluated in strict order (P0 → P1 → P2 → P3) with earlier conditions overriding later ones.
- From MX-mx05-h04: A deadline (d) combined with an urgent request (f) even without an executive sender (e) can trigger P1.
- From MX-mx05-h20: The presence of a, b, and c together is the only condition that guarantees P0.

## Execution Checklist
1. Parse email for six boolean facts:
   - a = service failure
   - b = customer's business affected
   - c = no workaround available
   - d = deadline stated
   - e = sender is an executive
   - f = urgent request explicitly made

2. Evaluate conditions in order:
   - If a ∧ b ∧ c → assign P0
   - Else if (d ∧ e) ∨ (d ∧ f) → assign P1
   - Else if f → assign P2
   - Else → assign P3

3. Verify that the sender's role (e) is correctly interpreted based on explicit title in email (e.g., "executive" vs. "project specialist").

## Cautions
- Strictly follow condition evaluation order; never skip or reorder conditions.
- Explicitly check for "executive" title in sender role to determine e.
- Deadlines (d) count even if distant, but must be explicitly stated.
- Urgent request (f) must be explicitly phrased (e.g., "act immediately") to trigger P1 or P2.

Current observations and environment feedback always override this skill.