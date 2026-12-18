---
name: state-prediction-q07-h02
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with shared operation reuse
---

## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
- **K1 (Blue, B):**
  - **BOTH_LEFT**: Move both B cards to the right half (positions 4–6).  
    *Example:* Trajectory H02, Step 3: B80 (pos1) and B91 (pos3) moved to positions 2 and 4.  
  - **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves]  
    *Example:* Trajectory H02, Step 4: B91 (pos4) moved to position 3.  
  - **BOTH_RIGHT**: Untested.  

- **K2 (Red, R):**
  - **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves]  
    *Example:* Trajectory H02, Step 1: R1 (pos2) and R73 (pos4) moved to positions 3 and 5.  
  - **BOTH_LEFT**/**BOTH_RIGHT**: Untested.  

- **K3 (Green, G):**
  - **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves]  
    *Example:* Trajectory H02, Step 6: G16 (pos6) moved to position 3.  
  - **BOTH_LEFT**/**BOTH_RIGHT**: Untested.  

### Observations
- **K1** consistently shifts B cards between halves based on their initial positions.  
- **K2** and **K3** exhibit split-specific behavior, but rules for other cases (e.g., BOTH_LEFT/BOTH_RIGHT) remain untested.  
- The terminal reward (1) in H02 is achieved via **K3** in a SPLIT case, validating its rule.  

### Unresolved Cases
- **K1** when both B cards are in the right half.  
- **K2** and **K3** in BOTH_LEFT/BOTH_RIGHT scenarios.  
- Potential interactions between multiple key presses (e.g., overlapping card movements).  

### Notes
- Rules are inferred from observed transitions in H02. Other trajectories may provide further validation.  
- Pressing a key always costs an action, even if the queue appears unchanged.
