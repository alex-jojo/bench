---
name: state-prediction-q04-h02
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**
1. **K2 (Green):** When both green cards are in the right half (positions 4–6), pressing **K2** moves the rightmost green card to the front (position 1).  
   - *Evidence:* Trajectory H02, Step 1: Initial queue `[R83, B23, R99, G27, B98, G98]` → After K2: `[G98, R83, B23, R99, G27, B98]` (G98, originally at position 6, moves to position 1).

2. **K3 (Blue):** When blue cards are split (one in left half, one in right half), pressing **K3** swaps the right blue card with the green card in position 4.  
   - *Evidence:* Trajectory H02, Step 2: Initial queue `[G98, R83, B23, R99, G27, B98]` → After K3: `[G98, R83, B23, B98, G27, R99]` (B98, originally at position 6, swaps with G27 at position 4).  
   - *Repetition:* Step 4: Same swap occurs (B23 at position 6 swaps with G27 at position 4).

3. **K1 (Red):** When red cards are split (one in left half, one in right half), pressing **K1** swaps the right red card with the blue card in position 3.  
   - *Evidence:* Trajectory H02, Step 3: Initial queue `[G98, R83, B23, B98, G27, R99]` → After K1: `[G98, R83, B98, G27, R99, B23]` (R99, originally at position 6, swaps with B23 at position 3).

**Unresolved Cases:**
- **K2 (Green):** No evidence for actions when greens are in `BOTH_LEFT` or `SPLIT` configurations.
- **K1 (Red):** No evidence for actions when reds are in `BOTH_LEFT` or `BOTH_RIGHT` configurations.
- **K3 (Blue):** No evidence for actions when blues are in `BOTH_LEFT` or `BOTH_RIGHT` configurations.

**Applicability:**  
Use the observed rules for their specific conditions. Avoid assuming they apply to untested cases (e.g., K2 with split greens). Prioritize tested configurations to achieve the goal efficiently.  

**Trajectory Reference:**  
- H02: Steps 1–4 demonstrate the rules above.
