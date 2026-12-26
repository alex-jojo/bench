---
name: state-prediction-r04-h14
description: |
  Provisional Skill for Instance
---

### Provisional Skill for Instance

**Observed Rules from Trajectory H14:**

1. **K2 (CD)**  
   - **If relationship between C and D is disconnected**, pressing K2 **adds CD**.  
   - *Evidence*: Step 2: Initial tracks `["AD"]` (no CD), after pressing K2, CD is added.  

2. **K3 (BE)**  
   - **If relationship between B and E is direct** (track BE exists), pressing K3 **removes BE**.  
     - *Evidence*: Step 1: Initial tracks `["AD", "BE"]`, after pressing K3, BE is removed.  
   - **If relationship between B and E is disconnected** (no BE track), pressing K3 **adds DE**.  
     - *Evidence*: Step 3: Initial tracks `["AD", "CD"]` (no BE), after pressing K3, DE is added.  

3. **K1 (AB)**  
   - **If relationship between A and B is disconnected** (no AB track), pressing K1 **removes AD**.  
     - *Evidence*: Step 4: Initial tracks `["AD", "CD", "DE"]` (no AB), after pressing K1, AD is removed.  

**Applicability and Uncertainties:**  
- These rules are derived from a single trajectory and may not generalize to all states. For example, the effect of K3 when BE is disconnected (adding DE instead of BE) is context-dependent and requires further validation.  
- **Unresolved cases**:  
  - What happens if K3 is pressed when BE is indirectly connected (e.g., via another station)?  
  - What tracks are edited for K1 when AB is direct or indirectly connected?  

**Trajectory ID**: H14  
**Key Observations**:  
- Direct edits on inspection pairs (K2, K3) when their relationship is disconnected/direct.  
- Non-intuitive edits (e.g., K3 adding DE instead of BE) suggest context-dependent logic.  

**Skill Summary**:  
Press K2 to add CD when C and D are disconnected. Press K3 to remove BE when it exists, or add DE when it does not. Press K1 to remove AD when A and B are disconnected. These actions were observed in trajectory H14 but require further testing for generalization.
