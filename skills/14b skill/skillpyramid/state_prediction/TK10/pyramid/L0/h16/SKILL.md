---
name: state-prediction-tk10-h16
description: |
  Skill: Valve Action Delta Rules from Trajectory H16
---

### Skill: Valve Action Delta Rules from Trajectory H16

**Supported Rules:**
- **V2 (B and C comparison):**  
  If **B > C** (HIGH), apply delta `[+1, -1, 0, -1]` to tanks A, B, C, D.  
  *Evidence:* Observed in steps 1–3 of H16, where V2 was opened repeatedly under HIGH (B > C) and consistently caused A+1, B-1, D-1.

- **V3 (C and D comparison):**  
  If **C > D** (HIGH), apply delta `[0, +1, -1, 0]` to tanks A, B, C, D.  
  *Evidence:* Observed in step 4 of H16, where V3 was opened under HIGH (C > D) and caused B+1, C-1.

**Unresolved Cases:**  
- No data exists for V2 in EQUAL (B = C) or LOW (B < C) cases.  
- No data exists for V3 in EQUAL (C = D) or LOW (C < D) cases.  
- No data confirms whether other valves (V1) follow similar logic.  

**Conclusion:**  
The trajectory confirms specific delta patterns for V2 (HIGH) and V3 (HIGH). Other scenarios remain untested and require further evidence.  

*Cited Trajectory:* H16 (steps 1–4).
