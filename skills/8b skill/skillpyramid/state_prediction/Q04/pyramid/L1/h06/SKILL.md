---
name: state-prediction-q04-h06
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04 with Reuse of Shared Operation
---

## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04 with Reuse of Shared Operation

### Supported Rules
1. **K1 (Red) - BOTH_LEFT**:  
   - **Rule**: Rotate the right half (positions 4–6) left by one.  
   - **Applicability**: When both red cards are in positions 1–3.  
   - **Evidence**: Trajectory H06, steps 1–2.  
     - Initial right half: `[G44, B65, B34]` → rotated left to `[B65, B34, G44]`.  
     - After second press: `[B65, B34, G44]` → rotated left to `[B34, G44, B65]`.  

2. **K2 (Green) - SPLIT**:  
   - **Rule**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for green | provides: relocating right green card to left half]  
   - **Applicability**: When one green card is in positions 1–3 and the other in 4–6.  
   - **Evidence**: Trajectory H06, step 3.  
     - Before: Green cards at positions 3 (left) and 5 (right).  
     - After: Green cards at positions 4 (right) and 6 (right). Non-green cards in the right half are rearranged.  

3. **K3 (Blue) - SPLIT**:  
   - **Rule**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for blue | provides: relocating right blue card to left half]  
   - **Applicability**: When one blue card is in positions 1–3 and the other in 4–6.  
   - **Evidence**: Trajectory H06, step 4.  
     - Before: Non-blue cards in right half: `[B34, G44, B65]`.  
     - After: Non-blue cards in right half: `[G44, B65, G5]` (swap `B34` and `G5`).  

### Unresolved Cases
- **K2 (Green) - SPLIT**:  
  - The exact mechanism for swapping green cards and non-green cards is not fully specified. Alternative explanations (e.g., swapping green cards directly) are possible but not ruled out.  
- **K3 (Blue) - SPLIT**:  
  - The rule assumes swapping non-blue cards in the right half, but no further steps confirm this.  

### Observations
- **Terminal Outcome**: Reward 0 (goal not reached within budget).  
- **Key Effects**: Pressing keys alters the queue based on color distribution, with clear patterns for K1 and partial evidence for K2/K3.  
- **Untested Possibilities**: Rules for other cases (e.g., K2/BOTH_LEFT or K3/BOTH_RIGHT) remain unverified.  

### Citations
- Trajectory H06: Steps 1–4 and final reward.  
- Inspection colors: `{"K1": "R", "K2": "G", "K3": "B"}`.
