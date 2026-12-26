# Hierarchical Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of six boolean facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f).

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if a (service failure), b (business impact), and c (no workaround) are all true → assign P0 immediately.
2. If not, check if (d ∧ e) or (d ∧ f) is true → assign P1.
3. If not, check if f (urgent request) is true → assign P2.
4. If none apply, default to P3.

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order**: Confirms the strict hierarchical sequence (a+b+c → P0, then (d+e) or (d+f) → P1, then f → P2).
- **MX-mx05-h04**: Demonstrates that when a, b, c are true, P0 is assigned even with additional factors like d and e.
- **MX-mx05-h16**: Clarifies that a, b, c, e being true without d or f still requires checking the hierarchy (P0 takes precedence over P1).

## Execution Checklist
1. **Verify a, b, c**: 
   - Confirm service failure (a) is explicitly stated.
   - Confirm customer's business is affected (b) and no workaround exists (c).
   - If all true, assign **P0** immediately.
2. **Check for P1** (if a+b+c not all true):
   - Confirm deadline (d) is stated.
   - Check if sender is executive (e) or urgent request (f) is present.
   - If (d ∧ e) or (d ∧ f) is true, assign **P1**.
3. **Check for P2** (if P1 not assigned):
   - Confirm if sender explicitly requests urgent action (f).
   - If true, assign **P2**.
4. **Default to P3** if none of the above conditions apply.

## Cautions
- **Strict Order**: Conditions must be evaluated in sequence (P0 → P1 → P2 → P3). Earlier conditions override later ones.
- **Urgent Request (f)**: A request to "follow the usual schedule" explicitly negates f, even if deadlines are near.
- **Service Failure (a)**: Must be explicitly confirmed (e.g., "service has failed") to trigger P0.

Current observations and environment feedback always override this skill.