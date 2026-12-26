# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchy of condition checks, where earlier conditions override later ones.

## Possible Strategies
1. Check if a (service failure), b (business impact), and c (no workaround) are all true → assign **P0**.
2. If not, check if (d ∧ e) or (d ∧ f) is true → assign **P1**.
3. If not, check if f (urgent request) is true → assign **P2**.
4. If none apply, default to **P3**.

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order** confirms the strict evaluation order: P0 → P1 → P2 → P3, with earlier conditions overriding later ones.
- **Hierarchical-Email-Priority-Evaluation** emphasizes that the presence of a true condition in an earlier step prevents evaluation of subsequent steps.
- **MX-mx05-h04** clarifies that (d ∧ e) triggers P1 even without an explicit urgent request (f), but only when d is true.
- **MX-mx05-h20** confirms that a ∧ b ∧ c must be checked first for P0, regardless of other factors.

## Execution Checklist
1. **Check for P0**: 
   - Confirm if **a (service failure)**, **b (business impact)**, and **c (no workaround)** are all true.
   - If true, assign **P0** immediately.

2. **Check for P1**:
   - If P0 is not triggered, evaluate:
     - **(d ∧ e)**: Is there a **deadline (d)** and is the sender an **executive (e)**?
     - **(d ∧ f)**: Is there a **deadline (d)** and an **urgent request (f)**?
   - If either is true, assign **P1**.

3. **Check for P2**:
   - If P1 is not triggered, check if **f (urgent request)** is explicitly stated.
   - If true, assign **P2**.

4. **Default to P3**:
   - If none of the above conditions are met, assign **P3**.

## Cautions
- **Strict Condition Order**: Conditions must be evaluated in the exact sequence (P0 → P1 → P2 → P3). Skipping or reordering steps may lead to incorrect priority assignments.
- **Explicit Urgency (f)**: The presence of urgent language (e.g., "act immediately") must be explicitly mapped to **f**. General urgency without explicit request does not count.
- **Deadline (d)**: Any stated deadline, regardless of proximity, triggers **d**. Avoid conflating deadlines with urgency requests.
- **No Overlapping Facts**: Each of the six facts (a-f) occurs exactly once across the three conditions. Ensure no fact is reused in multiple conditions.

Current observations and environment feedback always override this skill.