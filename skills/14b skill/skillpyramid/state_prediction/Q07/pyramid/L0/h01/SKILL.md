---
name: state-prediction-q07-h01
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**

1. **K1 (B - Blue):**
   - **BOTH_LEFT (both B cards in positions 1–3):** Rearrange using source positions `[4, 1, 2, 3, 5, 6]` (e.g., step H01-1).
   - **SPLIT (one B in 1–3, one in 4–6):** Rearrange using `[1, 2, 4, 5, 6, 3]` (e.g., step H01-4).
   - **BOTH_RIGHT (both B in 4–6):** Rearrange using `[1, 4, 3, 2, 5, 6]` (e.g., step H01-5).

2. **K2 (R - Red):**
   - **BOTH_LEFT (both R in 1–3):** Rearrange using `[5, 2, 3, 4, 1, 6]` (e.g., steps H01-6, H01-8).
   - **BOTH_RIGHT (both R in 4–6):** Rearrange using `[1, 3, 4, 5, 6, 2]` (e.g., step H01-3).

3. **K3 (G - Green):**
   - **SPLIT (one G in 1–3, one in 4–6):** Rearrange using `[1, 2, 6, 4, 5, 3]` (e.g., step H01-2).
   - **BOTH_RIGHT (both G in 4–6):** No change observed (step H01-7), but this case remains unresolved.

**Unresolved Cases:**
- **K3 (G)** when both cards are in the left (BOTH_LEFT) or when both are in the right (BOTH_RIGHT) in other contexts. The latter (BOTH_RIGHT) shows no change in one instance, but this may not generalize.

**Applicability:**
- Use the above rules for the observed branches. For unresolved cases (e.g., K3-BOTH_RIGHT), avoid assumptions and treat as untested.

**Citations:**
- Trajectory H01: Steps 1–8 confirm the rules for K1 (BOTH_LEFT/SPLIT/BOTH_RIGHT), K2 (BOTH_LEFT/BOTH_RIGHT), and K3 (SPLIT). Step H01-7 highlights uncertainty for K3-BOTH_RIGHT.
