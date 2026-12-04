---
name: state-prediction-tk11-h17
description: |
  Skill: Valve Effect Rules from Trajectory H17
---

### Skill: Valve Effect Rules from Trajectory H17

**Observed Rules:**
1. **V3 (C-D) when C is LOW**:  
   - **B increases by +1** (confirmed in steps 1 and 3 of H17).  
   - Other tanks (A, C, D) remain unchanged.  

2. **V2 (B-C) when B is HIGH**:  
   - **D decreases by -1** (step 2 of H17).  
   - Other tanks (A, B, C) remain unchanged.  

3. **V1 (A-B) when A is LOW**:  
   - **A increases by +1, B decreases by -1, D increases by +1** (step 4 of H17).  

4. **V1 (A-B) when A is EQUAL**:  
   - **A decreases by -1, B increases by +1** (step 5 of H17).  

**Unresolved Cases:**  
- Effects of **V1 when A is HIGH** (untested).  
- Effects of **V2 when B is LOW/EQUAL** (untested).  
- Effects of **V3 when C is HIGH/EQUAL** (untested).  

**Evidence:**  
- Rules 1–4 are derived from observed transitions in H17.  
- Unresolved cases remain **untested** and **not ruled out** by this trajectory.  

**Applicability:**  
- Apply observed rules to similar valve-comparison states.  
- Avoid assuming effects for untested scenarios (e.g., V3 with C HIGH).  

**Trajectory ID:** H17.
