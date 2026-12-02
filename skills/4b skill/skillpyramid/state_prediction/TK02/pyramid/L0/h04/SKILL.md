---
name: state-prediction-tk02-h04
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory establishes the following valve effects based on observed comparisons:  

- **V1 (A-B):** When **A < B (LOW)**, **A increases by +1**, **B remains unchanged (0)**.  
- **V2 (B-C):** When **B < C (LOW)**, **B increases by +1**, **C remains unchanged (0)**.  
- **V3 (C-D):**  
  - When **C = D (EQUAL)**, **C increases by +1**, **D remains unchanged (0)**.  
  - When **C < D (LOW)**, **C decreases by -1**, **D remains unchanged (0)**.  

**Unverified Cases:**  
- **V1 (A-B):** When **A > B (HIGH)**, effect is unknown.  
- **V2 (B-C):** When **B > C (HIGH)**, effect is unknown.  
- **V3 (C-D):** When **C > D (HIGH)**, effect is unknown.  

**Supported Rules:**  
- Valve effects are deterministic for observed comparison cases.  
- All changes apply simultaneously to affected tanks.  
- Negative levels are clamped to zero.  

**Unresolved Cases:**  
The evidence does not confirm or rule out effects for **HIGH** comparisons in any valve. These remain open to alternative explanations.  

**Trajectory ID:** H04  
**Observations:** Steps 1–8 confirm consistent effects for **LOW** and **EQUAL** comparisons, but **HIGH** scenarios are untested.
