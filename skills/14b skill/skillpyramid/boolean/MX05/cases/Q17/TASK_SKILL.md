# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a strict hierarchical evaluation of six boolean facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), and urgent request (f).

## Possible Strategies
Evaluate conditions in strict order: 
1. Check if a ∧ b ∧ c → assign P0 immediately.
2. If not, check if (d ∧ e) ∨ (d ∧ f) → assign P1.
3. If not, check if f → assign P2.
4. Default to P3 if none apply.

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order**: Confirms strict sequential evaluation where earlier conditions override later ones.
- **Hierarchical-Email-Priority-Evaluation**: Validates that (d ∧ e) combination maps to P1 when f is false.
- **MX-mx05-h04**: Demonstrates that (d ∧ e) without f results in P1, not P0.
- **MX-mx05-h16**: Shows that a, b, c, e without d/f should default to P1, not P0.
- **MX-mx05-h05**: Emphasizes that d and a are critical triggers for higher priorities even with e/f.

## Execution Checklist
1. **Check for P0**: 
   - Confirm if service failure (a), business impact (b), and no workaround (c) are all true.
   - If true, assign P0 and stop further checks.

2. **Check for P1**: 
   - Confirm if (deadline (d) ∧ executive sender (e)) OR (deadline (d) ∧ urgent request (f)) is true.
   - If true, assign P1 and stop further checks.

3. **Check for P2**: 
   - Confirm if urgent request (f) is true.
   - If true, assign P2 and stop further checks.

4. **Default to P3**: 
   - If none of the above conditions are met, assign P3.

## Cautions
- **Strict Evaluation Order**: Conditions must be evaluated in sequence (P0 → P1 → P2 → P3). Earlier conditions override later ones.
- **Deadline Alone Is Insufficient**: A deadline (d) only justifies higher priority when combined with e (executive) or f (urgent request).
- **Urgent Request Overrides Schedule**: If f is explicitly true, follow urgency over usual schedule instructions.
- **Service Failure Required for P0**: P0 requires all of a, b, and c to be true, even with deadlines or executive senders.

Current observations and environment feedback always override this skill.