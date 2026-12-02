---
name: state-prediction-q02-h07
description: |
  Skill: Card Rearrangement via Color-Driven Positioning
---

### Skill: Card Rearrangement via Color-Driven Positioning

**Supported Rules:**
1. **K1 (Blue):**
   - **Split (one left, one right):** Moves both cards to the left half, placing the **left card first** (original left half position) and the **right card second** (original right half position).  
     *Example:* Initial split (B72 in left, B56 in right) → after pressing K1, B56 (right card) moves to position 1, B72 (left card) to position 2.
   - **Both in left half:** Moves both cards to the right half, placing the **right card in the right half** (e.g., B56 moves to position 5, B72 remains in left half).  
     *Example:* Pressing K1 when both blues are in left half (positions 2 and 3) results in B56 moving to position 5.

2. **K2 (Green):**
   - **Both in right half:** Moves both cards to the left half, placing the **left card first** (original left half position) and the **right card second** (original right half position).  
     *Example:* Green cards G89 (position 4) and G71 (position 5) → after pressing K2, G71 (left card) stays in position 1, G89 (right card) moves to position 3.
   - **Split (one left, one right):** Moves the **right card** to the left half, preserving the left card's position.  
     *Example:* Green cards G71 (position 1) and G89 (position 6) → pressing K2 moves G89 to position 3, leaving G71 in position 1.

**Unresolved Cases:**
- **K1 (Blue) both in right half:** No observed example.  
- **K3 (Red):** Not tested in this trajectory.  
- **Exact order when both cards are in the same half:** For K1, the rule for both-left (e.g., positions 2 and 3) results in one card moving to the right half, but the exact mechanism (e.g., which card moves) remains ambiguous.

**Evidence Basis:**  
Trajectory H07 demonstrates consistent patterns for K1 and K2 across split and both-right scenarios. The terminal reward confirms the goal was achieved using these rules. Unresolved cases require further testing.
