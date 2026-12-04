---
name: state-prediction-tk11-h20
description: |
  **Skill:**
---

**Skill:**  
When opening a valve, the following changes are observed:  
- **V1 (A vs B):**  
  - **HIGH (A > B):** B increases by 1.  
  - **EQUAL (A = B):** A decreases by 1, B increases by 1.  
  - **LOW (A < B):** A increases by 1, B decreases by 1, D increases by 1.  
- **V2 (B vs C):**  
  - **EQUAL (B = C):** A increases by 1, B decreases by 1, D increases by 1.  
  - **LOW (B < C):** B decreases by 1, D increases by 1.  
- **V3 (C vs D):**  
  - **LOW (C < D):** B increases by 1.  

**Unresolved Cases:**  
- V2's **HIGH (B > C)** and V3's **HIGH (C > D)** and **EQUAL (C = D)** cases are untested in this trajectory.  
- All observed changes align with trajectory **H20** (e.g., steps 1–8).  

This skill captures confirmed behavior for observed comparisons but does not rule out alternative effects for untested cases.
