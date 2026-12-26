---
name: state-prediction-tk06-h08
description: |
  Skill: Valve Action Effects on Tank Levels
---

### Skill: Valve Action Effects on Tank Levels

**Observed Rules from Trajectory H08:**

1. **Valve V2 (B & C):**
   - **LOW Case (B < C):**  
     Change vector: `[+1, 0, -1, -1]`  
     *Example:* Step 1: `[4,2,3,9]` → `[5,2,2,8]`  
     *Observation:* Increases A by 1, decreases C and D by 1.
   - **EQUAL Case (B == C):**  
     *Unresolved Case:* Two conflicting observations:  
     - `[+1, 0, 0, 0]` (Step 2: `[5,2,2,8]` → `[6,2,2,8]`)  
     - `[0, 0, 0, 0]` (Step 4: `[7,2,2,8]` → `[7,2,2,8]`)  
     *Conclusion:* The EQUAL case may have variable effects, but `[+1, 0, 0, 0]` is supported by Step 2.

2. **Valve V1 (A & B):**
   - **HIGH Case (A > B):**  
     Change vector: `[+1, 0, -1, +1]`  
     *Example:* Step 3: `[6,2,2,8]` → `[7,2,1,9]`  
     *Observation:* Increases A and D, decreases C.

3. **Valve V3 (C & D):**
   - **LOW Case (C < D):**  
     *Untested Case:* Only observed in Step 5: `[7,3,2,7]` → `[7,3,2,7]` (no change).  
     *Hypothesis:* No effect, but further evidence is needed.

**Unresolved Cases:**  
- V2's EQUAL case behavior (conflicting deltas).  
- V3's effect when C < D (only zero change observed).  

**Applicability:**  
- Supported rules apply to the observed comparison cases.  
- Unresolved cases remain untested and require further data to confirm.  

**Cited Trajectory:**  
- H08: Steps 1–2 (V2 LOW/EQUAL), Step 3 (V1 HIGH), Step 5 (V3 LOW).
