---
name: state-prediction-q10-h13
description: |
  Skill: Rearrangement Rules for Q10
---

### Skill: Rearrangement Rules for Q10

**Supported Rules:**
- **K1 (G - Green):** When both green cards are in the *right half* (positions 4–6), pressing K1 swaps their positions.  
  - *Evidence:* Step 2 of H13: Green cards at positions 4 and 5 → swapped to 5 and 4.

- **K2 (B - Blue):** When blue cards are *split* (one in positions 1–3, one in 4–6), pressing K2 swaps their positions across halves.  
  - *Evidence:* Steps 1, 3, 4, and 5 of H13 show consistent cross-half swaps (e.g., blue at 2 and 4 → moved to 3 and 6).

**Unresolved Cases:**
- **K1 (G):** No evidence for *BOTH_LEFT* or *BOTH_RIGHT* when both green cards are in the left half (positions 1–3).  
- **K2 (B):** No evidence for *BOTH_LEFT* or *BOTH_RIGHT* (both blue cards in same half).  

**Applicability:**  
- Use K1 only when green cards are in the right half.  
- Use K2 only when blue cards are split.  
- Avoid assumptions for untested branches (e.g., K1 with both green cards in the left half).  

**Trajectory ID:** H13.
