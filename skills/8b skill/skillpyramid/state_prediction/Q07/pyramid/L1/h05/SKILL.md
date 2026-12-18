---
name: state-prediction-q07-h05
description: |
  Skill: Rearrangement Rules for Keys K1, K2, and K3 with shared card movement operations
---

### Skill: Rearrangement Rules for Keys K1, K2, and K3

#### **Supported Rules**
1. **Key K3 (Color G):**
   - **BOTH_LEFT**: When both green cards are in positions 1–3, move them to the first two positions, preserving their original order, and shift the remaining cards to the right.
     - *Example*: In trajectory H05, the green cards (G40, G72) at positions 2–3 were moved to positions 1–2, pushing R81 to the end.

2. **Key K1 (Color B):**
   - **SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, [reuse skill: card-halves-rearrangement | when: split case | provides: half-based card movement]. The left blue card (in 1–3) moves to the end, and the right blue card (in 4–6) moves to the left half.
     - *Example*: In trajectory H05, blue cards (B75, B87) at positions 3 and 4 were swapped to positions 6 and 3, respectively.

3. **Key K2 (Color R):**
   - **BOTH_RIGHT**: When both red cards are in positions 4–6, move them to the left half (positions 1–3) by shifting the first three cards rightward.
     - *Example*: In trajectory H05, red cards (R22, R81) at positions 4–5 were moved to positions 3–4, pushing G72 to the end.
   - **SPLIT**: When one red card is in positions 1–3 and the other in 4–6, [reuse skill: card-halves-rearrangement | when: split case | provides: half-based card movement]. Move both to the right half (positions 4–6) by shifting the left half rightward.
     - *Example*: In trajectory H05, red cards (R22, R81) at positions 3–4 were moved to positions 4–5, pushing B75 to the end.

#### **Unresolved Cases**
- **K1 (B):** No cases for BOTH_LEFT or BOTH_RIGHT have been observed.
- **K2 (R):** No cases for BOTH_LEFT have been observed.
- **K1 (B):** The rule for SPLIT assumes swapping, but alternative explanations (e.g., moving one card to the end and the other to the left) are possible without contradicting the observed steps.

#### **Evidence from Trajectory H05**
- The sequence of steps aligns with the rules above, achieving the goal state within the budget. No conflicting transitions were observed.
