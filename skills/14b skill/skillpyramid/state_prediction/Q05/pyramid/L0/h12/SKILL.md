---
name: state-prediction-q05-h12
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**
- **K1 (B):** When both blue cards are in the left half (positions 1–3), swap positions 3 and 5.  
  *Evidence:* Step 2 of trajectory H12 (before: [B63, B49, G55, G72, R50, R85]; after: [B63, B49, R50, G72, G55, R85]).

- **K2 (R):** When both red cards are in the right half (positions 4–6), swap positions 2 and 4.  
  *Evidence:* Step 1 of trajectory H12 (before: [B63, G72, G55, B49, R50, R85]; after: [B63, B49, G55, G72, R50, R85]).

- **K3 (G):**  
  - When both green cards are in the right half (positions 4–6), swap positions 1 and 4.  
    *Evidence:* Step 3 of H12 (before: [B63, B49, R50, G72, G55, R85]; after: [G72, B49, R50, B63, G55, R85]).  
  - When green cards are split (one in left, one in right), swap positions 1 and 5.  
    *Evidence:* Step 4 of H12 (before: [G72, B49, R50, B63, G55, R85]; after: [G55, G72, B49, R50, B63, R85]).  
  - When both green cards are in the left half (positions 1–3), swap positions 2 and 6, and swap positions 4 and 5.  
    *Evidence:* Step 5 of H12 (before: [G55, G72, B49, R50, B63, R85]; after: [G55, B49, R50, B63, R85, G72]).

**Unresolved Cases:**  
- No evidence exists for K3 when green cards are split in other configurations (e.g., one in position 1 and one in 6).  
- No evidence for K1 or K2 when their respective colors are split or both in the right/left in other scenarios.  

**Applicability:**  
These rules apply to the observed conditions in trajectory H12. They are provisional and may not generalize to untested states.
