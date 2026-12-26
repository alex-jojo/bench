---
name: state-prediction-tk06-h09
description: |
  **Skill: Valve Actions Based on Comparison Cases**
---

**Skill: Valve Actions Based on Comparison Cases**  

Observed rules from trajectory **H09**:  
- **V2 (B vs C)**:  
  - **HIGH** (B > C): Delta `[0, 0, +1, -1]` (Steps 1, 2, 5).  
- **V3 (C vs D)**:  
  - **LOW** (C < D): Delta `[0, +1, 0, -1]` (Steps 3, 4).  
  - **HIGH** (C > D): Delta `[0, +1, -1, +1]` (Step 6).  
- **V1 (A vs B)**:  
  - **LOW** (A < B): Delta `[-1, 0, 0, 0]` (Step 8).  

**Unresolved Cases**:  
- No observations for **EQUAL** comparisons (e.g., B = C, C = D, A = B).  
- No tested rules for **V1** when A ≥ B or **V2/V3** in other scenarios.  

**Evidence Rules Out**:  
- For tested cases (e.g., V2 HIGH), other delta patterns (e.g., `[0, +1, ...]`) are invalid.  
- The observed deltas are consistent across all instances of the same valve/comparison case.  

Apply these deltas when the respective comparison cases are confirmed. Avoid assuming rules for untested scenarios (e.g., EQUAL cases).
