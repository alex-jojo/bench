---
name: state-prediction-q04-h05
description: |
  Skill for Instance Q04
---

### Skill for Instance Q04

**Supported Rules:**

- **K1 (R):**  
  - *When both red cards are in the right half (positions 4–6, branch `BOTH_RIGHT`)*, the first and last cards of the queue are swapped.  
  - **Evidence:** Trajectory H05, steps 1 and 4.  
    - Step 1: `[B14, B12, G58, R88, R91, G48]` → `[G48, B12, G58, R88, R91, B14]` (swapped positions 1 and 6).  
    - Step 4: `[G48, G58, B12, R91, B14, R88]` → `[R88, G58, B12, R91, B14, G48]` (swapped positions 1 and 6).  

- **K2 (G):**  
  - *When both green cards are in the left half (positions 1–3, branch `BOTH_LEFT`)*, positions 2 and 4 are swapped.  
  - **Evidence:** Trajectory H05, step 2.  
    - Before: `[G48, B12, G58, R88, R91, B14]` → After: `[G48, R88, G58, B12, R91, B14]` (swapped positions 2 and 4).  

- **K3 (B):**  
  - *When both blue cards are in the right half (positions 4–6, branch `BOTH_RIGHT`)*, the effect is **unresolved**.  
  - **Observation:** Trajectory H05, step 3.  
    - Before: `[G48, R88, G58, B12, R91, B14]` → After: `[G48, G58, B12, R91, B14, R88]`.  
    - Blue cards (B12, B14) move from positions 4 and 6 to 3 and 5. However, the exact rule (e.g., swapping positions 3 and 5, or other transformations) is **unconfirmed** due to lack of additional data.  

**Unresolved Cases:**  
- No evidence for K1 or K2 when their target colors are split (`SPLIT`) or in the opposite half.  
- K3’s behavior in other branches (e.g., `BOTH_LEFT`, `SPLIT`) is untested.  

**Actionable Insight:**  
Use K1 to swap first/last cards when red cards are in the right half. Use K2 to swap positions 2 and 4 when green cards are in the left half. Avoid relying on K3’s behavior until further observations clarify its rules.  

**Citations:**  
- Trajectory H05: Steps 1–4 (K1, K2, K3 actions).
