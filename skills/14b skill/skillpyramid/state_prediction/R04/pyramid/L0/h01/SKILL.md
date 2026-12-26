---
name: state-prediction-r04-h01
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Rules Identified:**

1. **K2 (CD):**  
   - **If the relationship between C and D is direct** (track CD exists), **remove CD**.  
   - **If the relationship is indirect or disconnected**, **add CD**.  
   *Evidence:* Step 5 (direct → remove CD).

2. **K3 (BE):**  
   - **If the relationship between B and E is direct** (track BE exists), **remove BE**.  
   - **If the relationship is indirect** (connected via other stations), **add BE**.  
   *Evidence:* Steps 3 (direct → remove BE) and 4 (indirect → add BE).

3. **K1 (AB):**  
   - **If the relationship between A and B is indirect or disconnected**, **add AB**.  
   - **If the relationship is direct**, **add CE** (a track not directly related to the inspection pair).  
   *Evidence:*  
   - Step 1 (indirect → add AB).  
   - Step 6 (disconnected → add AB).  
   - Step 2 (direct → add CE, though this contradicts the "toggle" hypothesis).  

**Unresolved Cases:**  
- **K1's behavior when the relationship is direct** (e.g., adding CE) lacks a clear pattern. This could be an anomaly or a rule not tested elsewhere.  
- No evidence exists for K1 when AB is disconnected (but not indirect) or for K2/K3 when the relationship is disconnected (only indirect cases tested).  

**Conclusion:**  
The skill prioritizes toggling the inspection pair's track (add/remove) for K2 and K3 based on their pre-press relationship. For K1, the rule is partially consistent (add AB for non-direct relationships), but the direct case (adding CE) requires further testing.  

**Trajectory Cited:** H01 (Steps 1–6).
