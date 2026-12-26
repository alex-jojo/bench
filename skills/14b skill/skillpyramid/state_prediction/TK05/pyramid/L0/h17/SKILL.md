---
name: state-prediction-tk05-h17
description: |
  Skill: Valve Action Effects Based on Comparison Cases
---

### Skill: Valve Action Effects Based on Comparison Cases

**Observed Rules:**  
- **V1 (A-B comparison):** When A is **LOW** relative to B, opening V1 results in:  
  `[A-1, B+0, C+1, D+0]` (e.g., trajectory H17 steps 1–2).  
- **V2 (B-C comparison):** When B is **LOW** relative to C, opening V2 results in:  
  `[A+1, B+0, C+1, D+0]` (e.g., trajectory H17 steps 3–5).  

**Applicability:**  
These rules are confirmed by the observed transitions in **trajectory H17**. The changes align with the valve assignments and comparison logic.  

**Unresolved Cases:**  
- No evidence exists for V1 in **HIGH** (A > B) or **EQUAL** (A = B) cases.  
- No evidence exists for V2 in **HIGH** (B > C) or **EQUAL** (B = C) cases.  
- Other valves (V3) are not tested here.  

**Note:** A single trajectory cannot establish universal rules. Alternative explanations for untested scenarios remain possible.
