---
name: state-prediction-q01-h01
description: |
  Skill for Instance Q01
---

### Skill for Instance Q01

**Supported Rules:**
- **K1 (Red):**  
  - *If the two red cards are split (one in positions 1–3, one in 4–6), swap them.*  
  - *Evidence:* Step 2 (trajectory H01) swapped R4 and R8 after K1 pressed.

- **K2 (Blue):**  
  - *If the two blue cards are split, swap them.*  
    - *Evidence:* Step 1 (H01) swapped B7 and B2 after K2 pressed.  
  - *If both blue cards are in the right half (positions 4–6), move the leftmost blue card to the front.*  
    - *Evidence:* Step 3 (H01) moved B2 (position 4) to front after K2 pressed.

- **K3 (Green):**  
  - *If both green cards are in the right half (positions 4–6), swap them.*  
    - *Evidence:* Step 4 (H01) swapped G3 and G6 after K3 pressed.

**Unresolved Cases:**  
- **K2 (Blue):** Effects for *both cards in the left half* (positions 1–3) or *split* (if not tested here) are untested.  
- **K3 (Green):** Effects for *split* (one in 1–3, one in 4–6) or *both in left half* are untested.  
- **K1 (Red):** Effects for *both in left half* or *both in right half* are untested.  

**Applicability:**  
Use the above rules based on the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the two cards of the inspected color before each key press.  

**Cited Trajectory:** H01 (steps 1–4).
