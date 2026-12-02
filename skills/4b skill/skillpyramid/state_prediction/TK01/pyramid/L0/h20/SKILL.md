---
name: state-prediction-tk01-h20
description: |
  **Skill Output:**
---

**Skill Output:**  
The observed effects for each valve are determined by the comparison between their connected tanks:  

- **V1 (A-B):** When **A > B (HIGH)**, **A increases by +1**, **B remains unchanged**.  
- **V2 (B-C):** When **B < C (LOW)**, **B decreases by -1**, **C increases by +1**.  
- **V3 (C-D):** When **C > D (HIGH)**, **C increases by +1**, **D remains unchanged**.  

**Rules Established:**  
- Valves apply fixed deltas based on the comparison between their two connected tanks.  
- **V1** only tested in **HIGH** (A > B) cases.  
- **V2** only tested in **LOW** (B < C) cases.  
- **V3** only tested in **HIGH** (C > D) cases.  

**Unconfirmed Cases:**  
- **V1** in **EQUAL** (A = B) or **LOW** (A < B) scenarios.  
- **V2** in **EQUAL** (B = C) or **HIGH** (B > C) scenarios.  
- **V3** in **EQUAL** (C = D) or **LOW** (C < D) scenarios.  

**Trajectory ID:** H20  
**Observations:** The trajectory confirms the above rules for the tested cases but leaves other comparison outcomes unverified.
