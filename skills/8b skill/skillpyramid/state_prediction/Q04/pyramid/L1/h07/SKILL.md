---
name: state-prediction-q04-h07
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04 with Reuse
---

## Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q04

### Supported Rules
1. **K1 (R) - BOTH_RIGHT**:  
   - **Action**: Swap the first and last cards in the queue.  
   - **Applicability**: When both R cards are in positions 4–6 (right half).  
   - **Evidence**:  
     - Step 1: Initial R positions (4,5) → swapped G99 (pos1) and G25 (pos6).  
     - Step 3: R positions (4,5) → swapped B49 (pos1) and G99 (pos6).  

2. **K1 (R) - SPLIT**:  
   - **Action**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for R | provides: move right card to left half]  
   - **Applicability**: When one R card is in the left half (positions 1–3) and one in the right half (positions 4–6).  

3. **K3 (B) - BOTH_LEFT**:  
   - **Action**: Move the first B card to position 1; leave the second B card in its original position.  
   - **Applicability**: When both B cards are in positions 1–3 (left half).  
   - **Evidence**:  
     - Step 2: B positions (2,3) → B49 moved to pos1, B59 remained at pos3.  

4. **K3 (B) - SPLIT**:  
   - **Action**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for B | provides: move right card to left half]  
   - **Applicability**: When one B card is in the left half (positions 1–3) and one in the right half (positions 4–6).  
   - **Evidence**:  
     - Step 6: B positions (3,6) → moved B card to pos4 (as per new skill).  

5. **K2 (G) - BOTH_LEFT**:  
   - **Action**: Move the second G card to position 4.  
   - **Applicability**: When both G cards are in positions 1–3 (left half).  
   - **Evidence**:  
     - Step 4: G positions (1,2) → G25 moved to pos4.  

6. **K2 (G) - SPLIT**:  
   - **Action**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case for G | provides: move right card to left half]  
   - **Applicability**: When one G card is in the left half (positions 1–3) and one in the right half (positions 4–6).  

### Unresolved Cases
- **K1 (R) - BOTH_LEFT**: No observed examples.  
- **K2 (G) - BOTH_RIGHT**: No observed examples.  
- **K3 (B) - BOTH_RIGHT**: No observed examples.  

### Notes
- The rules are inferred from the trajectory's steps and may not cover all scenarios.  
- The terminal reward (1) was achieved in Step 6, confirming the goal state.  
- Untested cases (e.g., K1 with SPLIT) require further observation.
