---
name: state-prediction-tk05-h14
description: |
  The supported rules derived from the trajectory are:
---

The supported rules derived from the trajectory are:  
- **V1 (A and B)**: When the comparison between A and B is **LOW** (A < B), the delta is **[-1, 0, +1, 0]**.  
- **V3 (C and D)**: When the comparison between C and D is **HIGH** (C > D), the delta is **[0, -1, 0, -1]**.  

Unresolved cases include:  
- Other comparison cases for **V1** (EQUAL, HIGH) and **V3** (EQUAL, LOW).  
- **V2** (B and C) has no tested cases in this trajectory.  

The trajectory does not provide evidence for these unresolved scenarios, so they remain untested.
