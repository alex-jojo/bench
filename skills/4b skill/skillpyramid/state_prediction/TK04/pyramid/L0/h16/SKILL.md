---
name: state-prediction-tk04-h16
description: |
  **Skill Output:**
---

**Skill Output:**  
The supported rules for valve operations are derived from the trajectory:  
- **V1 (A/B):** When **A > B** (HIGH), apply `[1, 0, 0, 0]` (A increases by 1, others unchanged).  
- **V2 (B/C):** When **B > C** (HIGH), apply `[1, -1, 1, 0]` (A increases by 1, B decreases by 1, C increases by 1).  
- **V3 (C/D):** When **C > D** (HIGH), apply `[0, -1, 0, 1]` (B decreases by 1, D increases by 1).  

**Unresolved Cases:**  
- Rules for **EQUAL** or **LOW** comparisons (e.g., A = B, B < C, etc.) are not tested in this trajectory and cannot be inferred.  
- The effect of **V1/V2/V3** in non-HIGH cases remains unverified.  

**Trajectory Evidence:**  
- **H16**: Steps 1–4 confirm the HIGH-case rules for all valves.  
- **Unverified Possibility:** If a valve opens with a **LOW** comparison (e.g., B < C), the change vector could differ (e.g., B increases, C decreases).  

**Conclusion:**  
The rules for HIGH comparisons are validated by the trajectory, but other cases require further data.
