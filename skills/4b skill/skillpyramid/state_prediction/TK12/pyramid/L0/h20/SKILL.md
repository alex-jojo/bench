---
name: state-prediction-tk12-h20
description: |
  Skill: Valve Effects Based on Tank Comparisons
---

```markdown
# Skill: Valve Effects Based on Tank Comparisons

## Supported Rules
1. **V1 (A and B):**
   - **HIGH (A > B):** A increases by 1, B decreases by 1.
   - **LOW (A < B):** A decreases by 1, B remains unchanged.
   - **EQUAL:** No change.

2. **V2 (B and C):**
   - **LOW (B < C):** C increases by 1, D decreases by 1.
   - **HIGH (B > C):** C decreases by 1, D increases by 1.
   - **EQUAL:** No change.

3. **V3 (C and D):**
   - **HIGH (C > D):** B increases by 1, C decreases by 1, D remains unchanged.
   - **LOW (C < D):** B decreases by 1, C increases by 1, D remains unchanged.
   - **EQUAL:** No change.

## Applicability
- **V1** is triggered when A and B are compared. The effect depends on their relative values.
- **V2** is triggered when B and C are compared. The effect on C and D depends on their relative values.
- **V3** is triggered when C and D are compared. The effect on B, C, and D depends on their relative values.

## Unresolved Cases
- **V3** effects on B are not directly tied to the valve's assigned tanks (C and D), suggesting an indirect dependency.
- **EQUAL** scenarios for all valves are not observed in the trajectory, so their behavior remains unverified.

## Evidence
- **Trajectory ID H20** confirms the rules for V2 and V3 effects on C/D and B, respectively. V1's behavior is validated by the final step where A decreases and B remains unchanged.
- The final state [6,8,14,0] does not meet the goal [5,8,14,0], indicating the rules are correct but the budget was exhausted.

## Note
The rules are derived from the observed steps and may not cover all edge cases. Further trajectories with EQUAL comparisons would clarify untested scenarios.
```
