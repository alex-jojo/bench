---
name: state-prediction-q02-h05
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Key Actions and Observed Effects:**

- **K1 (B):**  
  - **SPLIT (cards in both halves):**  
    Move the **first card of the second half** to the **front of the first half**, then shift the first two cards of the first half to positions 2 and 3.  
    *Example (H05, Step 1):*  
    Before: `[R66, R29, B82 | G93, G35, B42]`  
    After: `[G93, R66, R29 | B82, G35, B42]`  

- **K2 (G):**  
  - **SPLIT (cards in both halves):**  
    Swap **positions 3 and 6**.  
    *Example (H05, Step 3):*  
    Before: `[R29, G93, R66 | B82, G35, B42]`  
    After: `[R29, G93, B42 | B82, G35, R66]`  

- **K3 (R):**  
  - **BOTH_LEFT (both cards in first half):**  
    Rotate the **first three cards left by two steps** (third → first, first → second, second → third).  
    *Example (H05, Step 2):*  
    Before: `[G93, R66, R29 | ...]`  
    After: `[R29, G93, R66 | ...]`  
  - **SPLIT (cards in both halves):**  
    Rotate the **second half (positions 4–6) left by one step**.  
    *Example (H05, Step 5):*  
    Before: `[... | B42, G35, R66]`  
    After: `[... | G35, R66, B42]`  

**Unresolved Cases:**  
- **BOTH_LEFT** and **BOTH_RIGHT** for K1 and K2 are untested.  
- No observations for K3's **BOTH_RIGHT** case.  

**Applicability:**  
These rules apply to the observed cases in trajectory H05. Other scenarios (e.g., different splits or both cards in one half) remain unverified.
