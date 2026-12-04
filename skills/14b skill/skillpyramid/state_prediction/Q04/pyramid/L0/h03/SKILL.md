---
name: state-prediction-q04-h03
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Observed Rules:**

1. **K1 (Red Inspection):**  
   - When both red cards are in the left half (positions 1–3), pressing **K1** reverses the right half (positions 4–6).  
   - *Evidence:* Trajectory H03, step 1:  
     - Before: `[R27, G75, R67, G19, B83, B81]`  
     - After: `[R27, G75, R67, B83, B81, G19]`  
     - Right half `G19, B83, B81` → reversed to `B83, B81, G19`.

2. **K2 (Green Inspection):**  
   - When green cards are **SPLIT** (one in left, one in right), pressing **K2** swaps the right green card with the card in position 3.  
   - *Evidence:* Trajectory H03, steps 2–4:  
     - Step 2: Green in positions 2 (left) and 6 (right). After K2: G19 (position 6) moves to 5, and R67 (position 3) moves to 6.  
     - Step 3: Green in positions 2 (left) and 5 (right). After K2: G19 (position 5) moves to 3, and B83 (position 3) moves to 5.  
     - Step 4: Green in positions 2 (left) and 4 (right). After K2: G19 (position 4) moves to 3, and B81 (position 3) moves to 4.  

**Unresolved Cases:**  
- **K3 (Blue Inspection):** No actions involving K3 are recorded in this trajectory. Its behavior is untested.  
- **K1 (BOTH_RIGHT/SPLIT):** Only one case of K1 with BOTH_LEFT is observed. Effects for BOTH_RIGHT or SPLIT are untested.  
- **K2 (BOTH_LEFT/BOTH_RIGHT):** No cases of K2 with green cards in BOTH_LEFT or BOTH_RIGHT are observed.  

**Applicability:**  
- Use K1 to reverse the right half when both red cards are in the left half.  
- Use K2 to swap the right green card with position 3 when green is split.  

**Unconfirmed Possibilities:**  
- K3’s effect is unknown.  
- K1 and K2 may have additional rules for other card distributions (e.g., K1 with BOTH_RIGHT, K2 with BOTH_LEFT/BOTH_RIGHT).  

**Note:** This skill is derived from the single trajectory H03 and does not guarantee success in other scenarios.
