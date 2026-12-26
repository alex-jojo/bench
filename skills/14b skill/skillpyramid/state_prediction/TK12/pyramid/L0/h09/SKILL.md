---
name: state-prediction-tk12-h09
description: |
  Skill: Valve Action Rules from Observed Trajectory
---

### Skill: Valve Action Rules from Observed Trajectory

**Supported Rules:**
1. **V2 (B-C) in LOW case (B < C):**  
   - Change vector: `[0, 0, +1, -1]`  
   - Observed in steps: H09 (initial to [8,3,6,9], then [6,4,8,6], etc.)  
   - Confirmed by consistent application of this delta when B < C.

2. **V1 (A-B) in HIGH case (A > B):**  
   - Change vector: `[-1, 0, +1, -1]`  
   - Observed in steps: H09 (from [8,3,6,9] → [7,3,7,8] and [7,3,7,8] → [6,3,8,7]).  
   - Confirmed by matching deltas when A > B.

3. **V3 (C-D) in HIGH case (C > D):**  
   - Change vector: `[0, +1, -1, 0]`  
   - Observed in step: H09 (from [6,3,8,7] → [6,4,7,7]).  
   - Confirmed by the delta when C > D.

**Unresolved Cases:**  
- Other comparison cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in LOW/EQUAL) are **untested** in this trajectory.  
- No evidence rules out these possibilities, but they are not supported by the observed data.

**Applicability:**  
- Use the confirmed rules for the observed comparison cases (e.g., V2 LOW, V1 HIGH, V3 HIGH).  
- Avoid assuming behavior for untested cases (e.g., V2 when B ≥ C).  

**Cited Trajectory:** H09 (steps 1–8).
