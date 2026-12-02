---
name: state-prediction-tk01-h01
description: |
  Skill: Valve Action Patterns from Trajectory H01
---

### Skill: Valve Action Patterns from Trajectory H01

**Observed Rules:**
1. **V1 (A-B)**: When **A > B (HIGH)**, increases A by +1 and C by +1 (e.g., Step 1 and 4: `[8,4,2,3]` → `[9,4,3,3]` and `[8,5,2,5]` → `[9,5,3,5]`).
2. **V2 (B-C)**: When **B > C (HIGH)**, increases B by +1 and D by +1 (e.g., Step 2 and 5: `[9,4,3,3]` → `[9,5,3,4]` and `[9,5,3,5]` → `[9,6,3,6]`).
3. **V3 (C-D)**: When **C < D (LOW)**, decreases A by -1 and C by -1, increases D by +1 (e.g., Step 3 and 6: `[9,5,3,4]` → `[8,5,2,5]` and `[9,6,3,6]` → `[8,6,2,7]`).

**Applicability:**  
These rules apply to the observed comparison states in trajectory H01. The changes are consistent across repeated cases (e.g., V1 HIGH in Steps 1 and 4).

**Unresolved Cases:**  
- **Untested possibilities**: The behavior of valves when comparisons are **EQUAL** (e.g., A = B for V1) or the opposite of observed cases (e.g., V3 when C ≥ D) is not determined by this trajectory.  
- **No evidence** for changes in other scenarios (e.g., V1 when A < B or V2 when B ≤ C).

**Conclusion:**  
This trajectory confirms specific valve action patterns for the tested comparison states. Future tasks should verify untested cases (e.g., EQUAL comparisons) to complete the rule set.
