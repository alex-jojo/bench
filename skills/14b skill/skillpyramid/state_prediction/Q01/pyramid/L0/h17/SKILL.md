---
name: state-prediction-q01-h17
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When both R cards are split (one in left half, one in right half), move the **right R card** to the **front** (left end).  
  - *Observed in H17, Step 1:* R44 (pos 1) and R61 (pos 4) → R61 moved to front, R44 shifted to pos 2.  

- **K2 (B):**  
  - If both B cards are in the **right half** (BOTH_RIGHT), move the **first B in the right half** to the **front**.  
    - *Observed in H17, Step 2:* B79 (pos 4) moved to front, B12 (pos 6) remained.  
  - If B cards are **split**, **swap** the two B cards.  
    - *Observed in H17, Step 3:* B79 (pos 1) and B12 (pos 6) swapped to [B12, ..., B79].  

- **K3 (G):** When both G cards are in the **right half** (BOTH_RIGHT), **swap** them.  
  - *Observed in H17, Step 4:* G72 (pos 4) and G61 (pos 5) swapped to [G61, G72].  

**Applicability:**  
- These rules apply to the observed cases in trajectory H17.  
- **Unresolved cases:**  
  - K1's behavior when both R cards are in the **left half** (BOTH_LEFT) or **right half** (BOTH_RIGHT) is **untested**.  
  - K2's behavior when both B cards are in the **left half** (BOTH_LEFT) is **untested**.  
  - K3's behavior when G cards are split is **untested**.  

**Note:** A single trajectory cannot confirm or refute rules for unobserved branches. For example, K1's action when R cards are BOTH_LEFT or BOTH_RIGHT remains unknown.
