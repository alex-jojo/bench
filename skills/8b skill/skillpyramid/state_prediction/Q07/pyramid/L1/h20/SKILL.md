---
name: state-prediction-q07-h20
description: |
  Skill: Rearrangement Rules for Keys in Q07 with Reused Halves Operation
---

### Skill: Rearrangement Rules for Keys in Q07

#### **Supported Rules**  
1. **K3 (Green)**  
   - **BOTH_RIGHT**: When both green cards are in positions 4–6, they are moved to positions 4 and 5, pushing the card originally at position 4 to position 6.  
     - *Example*: Step 1: G62 (5) and G66 (6) → G62 (4), G66 (5), R10 (6).  
   - **BOTH_LEFT**: When both green cards are in positions 1–3, the right green card (higher position) is moved to the end (position 6).  
     - *Example*: Step 5: G66 (1) and G62 (2) → G66 (6), G62 (2).  
   - **SPLIT**: [reuse skill: card-halves-rearrangement | when: K3 split case | provides: move right card to position 3]  

2. **K1 (Blue)**  
   - **BOTH_LEFT**: When both blue cards are in positions 1–3, they are swapped to positions 2 and 4.  
     - *Example*: Step 2: B62 (1) and B67 (3) → B62 (2), B67 (4).  
   - **SPLIT**: [reuse skill: card-halves-rearrangement | when: K1 split case | provides: swap left and right cards]  

3. **K2 (Red)**  
   - **SPLIT**: [reuse skill: card-halves-rearrangement | when: K2 split case | provides: swap left and right cards]  

---

#### **Unresolved Cases**  
- **K3 (SPLIT)**: The observed behavior in Step 3 (G66 moves to position 3) may involve swapping with position 6, but this is not fully generalized.  
- **K2 (BOTH_LEFT/BOTH_RIGHT)**: No steps with both red cards in the same half were observed, so rules for these cases remain untested.  

---

#### **Observations**  
- The trajectory failed to reach the goal within 5 steps, suggesting the rules may not be sufficient or the sequence of actions was suboptimal.  
- All steps used the same key and case rules consistently, confirming the rules are deterministic for the observed cases.  

#### **Citations**  
- Trajectory `H20` (Steps 1–5) provides direct evidence for the rules above.  
- The terminal reward of 0 confirms the goal was not achieved, but individual steps were valid.
