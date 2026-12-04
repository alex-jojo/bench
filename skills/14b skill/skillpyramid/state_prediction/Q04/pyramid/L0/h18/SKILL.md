---
name: state-prediction-q04-h18
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**
- **K1 (R):**  
  - *BOTH_LEFT*: When both R cards are in positions 1–3, pressing K1 swaps the rightmost card in the right half (position 6) with the leftmost card in the right half (position 4). Example: Trajectory H18, step 4: `[B4, R55, R57, B24, G39, G7]` → `[B4, R55, R57, G39, G7, B24]`.  
  - *SPLIT*: When R cards are split (one in left, one in right), pressing K1 swaps the right R card with the left G card. Example: Trajectory H18, step 3: `[B4, R55, G7, R57, B24, G39]` → `[B4, R55, R57, B24, G39, G7]`.  

- **K2 (G):**  
  - *BOTH_LEFT*: When both G cards are in positions 1–3, pressing K2 swaps the first G with the first R in the right half. Example: Trajectory H18, step 1: `[B4, G39, G7, R55, B24, R57]` → `[B4, R55, G7, G39, B24, R57]`.  

- **K3 (B):**  
  - *SPLIT*: When B cards are split (one in left, one in right), pressing K3 swaps the rightmost non-B card in the right half with the rightmost G card. Example: Trajectory H18, step 2: `[B4, R55, G7, G39, B24, R57]` → `[B4, R55, G7, R57, B24, G39]`.  

**Unresolved Cases:**  
- Effects of K1 when both R cards are in the right half (BOTH_RIGHT).  
- Effects of K2 when both G cards are in the right half or split.  
- Effects of K3 when both B cards are in the left or right half.  

**Cited Trajectory:** H18.  
**Note:** These rules are derived from a single trajectory and may not generalize without further testing.
