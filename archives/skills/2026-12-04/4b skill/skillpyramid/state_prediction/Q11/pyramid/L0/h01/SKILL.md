---
name: state-prediction-q11-h01
description: |
  Skill: Color-Driven Card Rearrangement
---

### Skill: Color-Driven Card Rearrangement  
**Rules:**  
1. **BOTH_LEFT (cards in positions 1–3):**  
   - Pressing the key swaps the two cards of the color to the right half, reversing their order.  
   - **Example:** Step 2 (K3, B): B64 (1) and B58 (2) → B58 (2) and B64 (4).  

2. **BOTH_RIGHT (cards in positions 4–6):**  
   - Pressing the key moves the two cards to the left half, preserving their order.  
   - **Example:** Step 1 (K2, G): G80 (4) and G13 (5) → G80 (3) and G13 (4).  

3. **SPLIT (one card in each half):**  
   - Pressing the key moves the left card to the left half (unchanged) and the right card to the right half (unchanged).  
   - **Example:** Step 5 (K2, G): G13 (1) and G80 (6) → G13 (1) and G80 (4).  

**Unresolved Case:**  
- **Step 3 (K1, R):** Both R cards in the right half (R5, R89) are moved to the left and right halves, respectively (R5 → 2, R89 → 6). This contradicts the "BOTH_RIGHT" rule (preserving order), suggesting an untested possibility where one card is moved to the left and the other remains in the right.  

**Supported by Trajectory H01:**  
- All steps align with the rules above, leading to the goal state.  
- The terminal reward (1) confirms the goal was reached within the budget.  

**Unverified Rule:**  
- The exception in step 3 (BOTH_RIGHT → one card moved to left, one stays in right) is untested and not generalized. Alternative explanations include incomplete rules or edge-case behavior.  

**Applicability:**  
- Rules apply to the same key and case (e.g., K2, K3, K1) consistently in the given trajectory.  
- The skill assumes the same rearrangement rule for each key and case.
