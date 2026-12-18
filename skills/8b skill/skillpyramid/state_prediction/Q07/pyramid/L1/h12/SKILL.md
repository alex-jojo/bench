---
name: state-prediction-q07-h12
description: |
  Skill: Rearrangement Rules for Keys Based on Color and Position Cases with Reuse of Shared Halves Operation
---

### Skill: Rearrangement Rules for Keys Based on Color and Position Cases

#### **Supported Rules**  
1. **K1 (Blue, "B")**  
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K1 moves them to positions 2 and 4.  
   - **BOTH_RIGHT**: When both B cards are in positions 4–6, pressing K1 moves them to positions 4 and 5.  
   - **SPLIT**: When one B card is in 1–3 and the other in 4–6, [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping].  

2. **K3 (Green, "G")**  
   - **BOTH_RIGHT**: When both G cards are in positions 4–6, pressing K3 moves them to positions 4 and 5.  
   - **BOTH_LEFT**: When both G cards are in positions 1–3, pressing K3 moves them to positions 2 and 5.  
   - **SPLIT**: When one G card is in 1–3 and the other in 4–6, [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping].  

3. **K2 (Red, "R")**  
   - **BOTH_LEFT**: When both R cards are in positions 1–3, pressing K2 moves the right R card to the right half.  
   - **SPLIT**: When one R card is in 1–3 and the other in 4–6, [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card swapping].  
   - **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K2 moves the left R card to the left half.  

#### **Key Observations**  
- The rules are derived from trajectory H12, where the sequence of presses achieved the goal state.  
- **BOTH_LEFT** and **BOTH_RIGHT** cases for K1 and K3 show consistent shifts (right/left by one position).  
- **SPLIT** behavior for K2 and other keys uses the shared card-halves-rearrangement operation.  
- **Unresolved**: Rules for K1/BOTH_RIGHT, K3/BOTH_LEFT, and K2/BOTH_RIGHT remain untested.  

#### **Implications**  
- The observed rules align with the goal state achieved in H12.  
- A single trajectory cannot confirm general rules (e.g., K1/BOTH_RIGHT may involve different logic).  
- Future steps should validate untested cases to refine the rule set.  

**Citation**: Trajectory H12 demonstrates the applicability of these rules in the recorded conditions.
