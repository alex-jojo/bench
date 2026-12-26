---
name: state-prediction-tk04-h10
description: |
  Skill: Valve Action Rules from Trajectory H10
---

### Skill: Valve Action Rules from Trajectory H10

**Observed Rules:**
1. **V1 (A-B Valve):** When **A is LOW** relative to B (A < B), opening V1 increases **B by +1** and leaves A, C, D unchanged.  
   - Evidence: Steps 2-4 of H10 (B increments from 8 → 11 while A remains 5).

2. **V2 (B-C Valve):** When **B is EQUAL** to C (B = C), opening V2 increases **B and C by +1** each.  
   - Evidence: Step 1 of H10 (B and C both increase from 7 → 8).

**Unresolved Cases:**  
- No evidence for V1 when A is HIGH or EQUAL to B.  
- No evidence for V2 when B is HIGH or LOW relative to C.  
- No evidence for V3 (C-D Valve) in this trajectory.

**Applicability:**  
- Use the observed rules for V1 (LOW case) and V2 (EQUAL case) in future tasks.  
- Avoid assuming rules for untested cases (e.g., V1 with A ≥ B, V2 with B ≠ C).  

**Cited Trajectory:** H10 (steps 1–4).
