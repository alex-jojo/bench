---
name: state-prediction-tk04-h08
description: |
  Skill: Valve Delta Vectors Based on Observed Trajectory
---

### Skill: Valve Delta Vectors Based on Observed Trajectory

**Rules Extracted:**
1. **Valve V1 (A-B):**
   - **HIGH (A > B):** Δ = [1, 0, -1, 1]  
     *Example:* Step 2 (before [8,4,9,9] → after [9,4,8,10]).  
     *Effect:* A increases by 1, C decreases by 1, D increases by 1. B remains unchanged.

2. **Valve V2 (B-C):**
   - **LOW (B < C):** Δ = [0, 0, 0, 1]  
     *Example:* Step 4 (before [10,4,9,9] → after [10,4,9,10]).  
     *Effect:* D increases by 1. B, C, and A remain unchanged.

3. **Valve V3 (C-D):**
   - **LOW (C < D):** Δ = [1, 0, 1, -1]  
     *Example:* Step 1 (before [7,4,8,10] → after [8,4,9,9]).  
     *Effect:* A increases by 1, C increases by 1, D decreases by 1. B remains unchanged.

**Unresolved Cases:**
- **V1, EQUAL or LOW:** Not observed in the trajectory.  
- **V2, HIGH or EQUAL:** Not observed in the trajectory.  
- **V3, HIGH or EQUAL:** Not observed in the trajectory.  

**Key Observations:**
- The delta vectors are fixed per valve and comparison case.  
- Changes to non-connected tanks (e.g., A in V3 steps) are consistent across observed cases.  
- The trajectory confirms that the same delta vector applies to all four tanks simultaneously, even if only two are directly connected.  

**Note:** This skill applies only to the observed cases in the provided trajectory. Other scenarios (e.g., V1 in EQUAL) require further data.
