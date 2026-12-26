---
name: state-prediction-q07-h14
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K2 (Red):** When both red cards are in positions 1–3 (`BOTH_LEFT`), pressing K2 swaps positions 1 and 5.  
  - *Evidence:* Step 1: Initial queue `[G16, R1, R73, ...]` → After K2: `[B80, R1, R73, ...]` (G16 ↔ B80 at positions 1 and 5).

- **K1 (Blue):** When both blue cards are in positions 1–3 (`BOTH_LEFT`), pressing K1 swaps positions 1 and 4.  
  - *Evidence:* Step 7: Initial queue `[B80, R1, B91, G16, ...]` → After K1: `[G16, B80, R1, B91, ...]` (B80 ↔ G16 at positions 1 and 4).

- **K1 (Blue):** When blue cards are split (one in 1–3, one in 4–6), pressing K1 moves the right blue card to position 3 or 5 depending on its initial location.  
  - *Evidence:* Step 2 (split at 1 and 6): B91 moved to position 5. Step 5 (split at 1 and 4): B91 moved to position 3.

**Unresolved Cases:**
- **K3 (Green):** When both green cards are in the right half (`BOTH_RIGHT`), the exact rearrangement is inconsistent.  
  - *Observations:* In Step 4 (positions 4 and 6), green cards moved to 5 and 6 (G16 ↔ B91 at 4 and 5). In Step 6 (positions 4 and 5), green cards swapped to 4 and 6 (G12 ↔ R73 at 5 and 6). No clear pattern yet.

**Applicability:**
- Use the supported rules for `BOTH_LEFT` and `SPLIT` cases. For `BOTH_RIGHT` (K3), avoid assumptions and test further.

**Trajectory IDs:** H14 (Steps 1–7)  
**Observations:** Confirmed K2/K1 behavior in `BOTH_LEFT` and K1 in `SPLIT`. K3's `BOTH_RIGHT` rule remains uncertain.
