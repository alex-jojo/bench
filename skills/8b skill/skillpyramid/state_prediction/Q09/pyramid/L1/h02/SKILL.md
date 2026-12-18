---
name: state-prediction-q09-h02
description: |
  Skill: Color-specific card movement rules for K1, K2, K3 using position-based framework
---

## Skill: Color-specific card movement rules for K1, K2, K3 using position-based framework

### Supported Rules
- **K1 (Red):**
  - **BOTH_LEFT:** Move the right red card to position 6 (end of right half).  
    *Example:* Trajectory H02, Step 2 (red cards at 2,3 → 2,6).  
  - **SPLIT:** Move the left red card to the next position in the right half.  
    *Example:* Trajectory H02, Step 3 (red at 2,6 → 3,6).  

- **K2 (Blue):**
  - **SPLIT:** Move the left blue card to position 5 (right half).  
    *Example:* Trajectory H02, Step 1 (blue at 1,4 → 5,4).  

- **K3 (Green):**
  - **SPLIT:** Move the right green card to position 4 (right half).  
    *Example:* Trajectory H02, Step 6 (green at 2,5 → 2,4).  

### Unresolved Cases
- **K1 SPLIT:** In some steps (e.g., Step 4), the left red card moves to position 4 (right half), but the exact pattern depends on adjacent card positions.  
- **K3 BOTH_RIGHT:** No observed case; rules for this scenario are untested.  
- **K2 BOTH_LEFT/BOTH_RIGHT:** No observed cases; rules for these scenarios are untested.  

### Observations
- The terminal reward (1) confirms the goal was achieved within the budget.  
- Pressing a key with no effect (e.g., Step 7) indicates the queue was already in the goal state.  
- All rules are derived from the provided trajectory (H02) and its transitions.  

[reuse skill: position-based-rearrangement | when: color-specific movement | provides: position-based card movement framework]

## Workflow
1. [reuse skill: position-based-rearrangement | when: color-specific movement | provides: position-based card movement framework]
2. Based on the identified case (split/both-left/both-right), apply color-specific movement rules:
   - For K1 (Red): 
     - BOTH_LEFT → Move right red card to position 6
     - SPLIT → Move left red card to next position in right half
   - For K2 (Blue): 
     - SPLIT → Move left blue card to position 5
   - For K3 (Green): 
     - SPLIT → Move right green card to position 4

## Verification
Confirm card positions match expected rearrangement patterns for the identified case, ensuring color-specific rules are applied after case detection.

## Constraints / Guardrails
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action
