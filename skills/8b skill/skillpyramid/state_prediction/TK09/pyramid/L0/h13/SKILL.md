---
name: state-prediction-tk09-h13
description: |
  Skill: Observed Valve Delta Rules for Comparison Cases
---

### Skill: Observed Valve Delta Rules for Comparison Cases

**Rules Extracted from Trajectory H13:**

1. **Valve V1 (A & B):**  
   - **Comparison: HIGH (A > B)** → Delta: `[0, -1, +1, +1]`  
     *Example:* Before `[8,6,3,3]` → After `[8,5,4,4]` (A unchanged, B decreases by 1, C/D increase by 1).  

2. **Valve V2 (B & C):**  
   - **Comparison: HIGH (B > C)** → Delta: `[0, +1, -1, +1]`  
     *Example:* Before `[8,5,4,4]` → After `[8,6,3,5]` (B increases by 1, C decreases by 1, D increases by 1).  

3. **Valve V3 (C & D):**  
   - **Comparison: LOW (C < D)** → Delta: `[-1, 0, 0, +1]`  
     *Example:* Before `[7,7,2,6]` → After `[7,7,2,7]` (A decreases by 1, D increases by 1; C/B unchanged).  

**Unresolved Cases:**  
- **Other comparison cases (EQUAL, LOW for V1/V2, HIGH for V3)** are not tested in the trajectory.  
- **Rules for these cases** may differ and are not confirmed by the provided data.  

**Key Observations:**  
- All deltas apply simultaneously to all four tanks, even though only two are directly associated with the valve.  
- The delta vectors are fixed per valve and comparison case, with no overlap in tank adjustments.  
- The trajectory’s reward of 0 indicates the task failed, but the rules are validated for the observed steps.  

**Note:** This skill applies only to the specific comparison cases and valve actions observed in the given trajectory. Alternative rules may exist for untested scenarios.
