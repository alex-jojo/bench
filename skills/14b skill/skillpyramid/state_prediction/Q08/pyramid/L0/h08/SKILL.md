---
name: state-prediction-q08-h08
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**
1. **K1 (G) - BOTH_RIGHT:** When both green cards are in positions 4–6, rotate the first five positions **left by one**.  
   - Observed in steps 2 and 3 of trajectory H08.  
   - Example: Before `[R93, B96, R7, B38, G93, G74]` → After `[G93, R93, B96, R7, B38, G74]`.

2. **K3 (B) - BOTH_LEFT:** When both blue cards are in positions 1–3, **swap positions 2 and 6**.  
   - Observed in step 1 of trajectory H08.  
   - Example: Before `[B96, G74, B38, G93, R93, R7]` → After `[B96, R7, B38, G93, R93, G74]`.

3. **K2 (R) - SPLIT:** When red cards are split (one in 1–3, one in 4–6), **move the left red to position 6 and the right red to position 3**.  
   - Observed in step 4 of trajectory H08.  
   - Example: Before `[G93, R93, B96, R7, B38, G74]` → After `[G93, B96, R7, B38, G74, R93]`.

**Unresolved Cases:**  
- No evidence for K1 (G) when cards are **SPLIT** or **BOTH_LEFT**.  
- No evidence for K2 (R) when cards are **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for K3 (B) when cards are **SPLIT** or **BOTH_RIGHT**.  

**Trajectory Reference:** H08 (steps 1–4).
