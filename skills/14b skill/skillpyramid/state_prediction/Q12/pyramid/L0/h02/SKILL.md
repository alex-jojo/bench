---
name: state-prediction-q12-h02
description: |
  Provisional Skill for Instance Q12
---

### Provisional Skill for Instance Q12

**Supported Rules:**
- **K3 (R) - BOTH_LEFT:** When both R cards are in positions 1–3, pressing K3 rotates the left half left by one.  
  *Evidence:*  
  - Step 2: `[B11, R44, R18, ...]` → `[R18, B11, R44, ...]` (rotates left half [B11, R44, R18] → [R18, B11, R44]).  
  - Step 3: `[R18, B11, R44, ...]` → `[R44, R18, B11, ...]` (rotates left half [R18, B11, R44] → [R44, R18, B11]).  

- **K1 (B) - BOTH_RIGHT:** When both B cards are in positions 4–6, pressing K1 swaps the two B cards and moves the third card (R18) to position 6.  
  *Evidence:*  
  - Step 5: `[..., B11, B19, G50, R18]` → `[..., B19, G50, R18, B11]` (B cards at 4–5 swapped, R18 moved to 6).  

- **K2 (G) - SPLIT:** When G cards are split (one in 1–3, one in 4–6), pressing K2 swaps the G cards and moves the R card from position 6 to position 3.  
  *Evidence:*  
  - Step 1: `[..., G50, ..., G2, R18]` → `[..., R18, ..., G2, G50]` (G50 and G2 swapped, R18 moved from 6 to 3).  

**Unresolved Cases:**  
- **K3 (R) - SPLIT:** No observed rule for when R cards are split (e.g., Step 6: `[..., R44, ..., R18]` → `[..., R44, ..., R18, B19]`—no clear pattern).  
- **K1 (B) - SPLIT:** When B cards are split (e.g., Step 4: B11 in 3, B19 in 4), pressing K1 swaps B cards and moves G2 to position 1, but this behavior is untested in other contexts.  
- **K2 (G) - BOTH_LEFT/BOTH_RIGHT:** No trajectories tested G cards in same half.  

**Applicability:**  
- Use **K3 (BOTH_LEFT)** to rotate left half for R cards.  
- Use **K1 (BOTH_RIGHT)** to swap B cards and move R18 to end.  
- Use **K2 (SPLIT)** to swap G cards and move R card from 6 to 3.  
- Avoid assumptions for untested cases (e.g., K3/SPLIT, K1/SPLIT, K2/BOTH).  

**Trajectory Evidence:**  
- *H02* Steps 1–3 (K3/BOTH_LEFT), Step 5 (K1/BOTH_RIGHT), Step 1 (K2/SPLIT).
