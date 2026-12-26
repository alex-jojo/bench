---
name: state-prediction-tk03-h04
description: |
  Skill: Valve Action Effects from Trajectory H04
---

### Skill: Valve Action Effects from Trajectory H04

**Observed Rules:**
- **V1 (A-B):** If A > B (HIGH), A increases by 1.  
  *Evidence:* Steps 1–2: [11,7,5,5] → [12,7,5,5] → [13,7,5,5].  

- **V2 (B-C):** If B > C (HIGH), D increases by 1.  
  *Evidence:* Steps 3–4 and 7–8: [13,7,5,5] → [13,7,5,6] → [13,7,5,7]; [11,9,7,8] → [11,9,7,9].  

- **V3 (C-D):** If C < D (LOW), A decreases by 1, B increases by 1, C increases by 1.  
  *Evidence:* Steps 5–6: [13,7,5,7] → [12,8,6,7] → [11,9,7,7].  

**Unresolved Cases:**  
- No evidence for V1 (EQUAL/LOW), V2 (EQUAL/LOW), or V3 (EQUAL/HIGH).  
- No data on simultaneous valve interactions or edge cases (e.g., negative levels).  

**Applicability:**  
These rules apply to the specific comparison cases and valves observed in H04. Future tasks should verify untested scenarios.  

**Trajectory Cited:** H04.
