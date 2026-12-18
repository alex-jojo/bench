---
name: state-prediction-tk04-h06
description: |
  Skill: Valve Delta Rules Based on Comparison Cases
---

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V2 (B & C):**
   - **Comparison Case LOW (B < C):** Delta = `[0, 0, 0, +1]` (D increases by 1).  
     *Example:* Trajectory H06, Step 1: `[6,5,9,6]` → `[6,5,9,7]` (D increases by 1).

2. **Valve V3 (C & D):**
   - **Comparison Case HIGH (C > D):** Delta = `[0, -1, 0, +1]` (B decreases by 1, D increases by 1).  
     *Example:* Trajectory H06, Step 2: `[6,5,9,7]` → `[6,4,9,8]` (B decreases by 1, D increases by 1).

3. **Valve V1 (A & B):**
   - **Comparison Case HIGH (A > B):** Delta = `[+1, 0, -1, +1]` (A increases by 1, C decreases by 1, D increases by 1).  
     *Example:* Trajectory H06, Step 5: `[6,4,9,10]` → `[7,4,8,11]` (A increases by 1, C decreases by 1, D increases by 1).

**Applicability:**
- These rules apply **only** to the observed comparison cases in the trajectory. Other cases (e.g., EQUAL or HIGH for V2, or LOW for V3) are **untested** and could have different deltas.  
- The deltas are applied **simultaneously** to all four tanks, regardless of the valve's assigned tanks, as inferred from the data.

**Unresolved Cases:**
- **Valve V2 in HIGH/EQUAL cases:** No evidence from the trajectory to determine deltas.  
- **Valve V3 in LOW cases:** No evidence to determine deltas.  
- **Valve V1 in EQUAL/LOW cases:** No evidence to determine deltas.  

**Evidence:**
- Trajectory H06 demonstrates that the rules above produce the observed after states.  
- The reward of 1 confirms the goal was achieved within the budget, validating the consistency of these deltas.  

**Note:** This skill is specific to the provided trajectory and does not generalize to all possible scenarios. Alternative rules could exist for untested cases.
