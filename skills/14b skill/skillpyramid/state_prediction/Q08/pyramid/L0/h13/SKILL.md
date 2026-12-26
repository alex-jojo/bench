---
name: state-prediction-q08-h13
description: |
  Skill for Instance Q08
---

### Skill for Instance Q08

**Supported Rules:**
- **K2 (Red) - BOTH_LEFT:** When both red cards are in the front half (positions 1–3), the first element of the second half (position 4) is moved to the front, and the first three elements are shifted right.  
  - *Evidence:* Trajectory H13, step 1:  
    Before: `[R37, B45, R68, G46, B24, G35]`  
    After: `[G46, R37, B45, R68, B24, G35]`  
    Rule: `new_queue = [4, 1, 2, 3, 5, 6]`.

- **K3 (Blue) - SPLIT:** When blue cards are split (one in front half, one in back half), the first three elements are rotated right by one position (e.g., `[a, b, c]` → `[c, a, b]`).  
  - *Evidence:* Trajectory H13, steps 3–4:  
    Before: `[G35, G46, R37, B45, R68, B24]` → After: `[R37, G35, G46, B45, R68, B24]`  
    Before: `[R37, G35, G46, B45, R68, B24]` → After: `[G46, R37, G35, B45, R68, B24]`.

**Unresolved Cases:**  
- The exact rule for **K3 - SPLIT** in step 2 (H13, step 2) remains ambiguous due to conflicting patterns. The observed outcome involved moving the last element to the front, which deviates from the rotation rule inferred from later steps. This discrepancy may require further data to resolve.

**Applicability:**  
- Use the **BOTH_LEFT** rule for K2 when both red cards are in the front half.  
- Use the **SPLIT** rotation rule for K3 when blue cards are split.  
- Avoid assuming the SPLIT rule applies to all scenarios without additional evidence (e.g., step 2 of H13).  

**Trajectory Cited:** H13.
