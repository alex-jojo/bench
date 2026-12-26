---
name: state-prediction-tk10-h07
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**
- **V1 (A-B):** When **A < B** (LOW), opening V1 decreases B by 1 and increases D by 1.  
  *Evidence from H07 steps 2 and 6: [4,7,8,9] → [4,6,8,11] and [4,6,8,14] → [4,5,8,15].*
- **V2 (B-C):** When **B < C** (LOW), opening V2 increases D by 1.  
  *Evidence from H07 steps 1–5: [4,7,8,9] → [4,7,8,10], [4,6,8,11] → [4,6,8,12], etc.*

**Unresolved Cases:**
- **V1 (A-B):** Effects for **A = B** (EQUAL) or **A > B** (HIGH) are untested.  
- **V2 (B-C):** Effects for **B = C** (EQUAL) or **B > C** (HIGH) are untested.  
- **V3 (C-D):** No observations involve V3 in this trajectory.

**Application:**  
Use the observed rules for V1 and V2 when their respective comparison cases (LOW) are confirmed. Avoid assuming effects for untested cases (EQUAL/HIGH) or other valves (V3).
