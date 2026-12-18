---
name: state-prediction-q07-h08
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07 with reused card-halves-rearrangement
---

# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

## Supported Rules

### **K1 (Blue)**
- **BOTH_LEFT**: Move both blue cards to positions 2 and 3.  
  *Example*: In step 2, blue cards at positions 4 and 5 (BOTH_RIGHT) were moved to 2 and 4.  
- **BOTH_RIGHT**: Move both blue cards to positions 4 and 5.  
  *Example*: In step 2, blue cards at positions 4 and 5 (BOTH_RIGHT) were moved to 2 and 4 (conflict, but inferred as SPLIT).  
- **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves]  
  *Example*: In step 3, blue cards at positions 2 and 5 (SPLIT) were moved to 2 and 4.

### **K2 (Red)**
- **BOTH_LEFT**: Move both red cards to positions 1 and 2.  
  *Example*: In step 4, red cards at positions 5 and 6 (BOTH_RIGHT) were moved to 4 and 5.  
- **BOTH_RIGHT**: Move both red cards to positions 4 and 5.  
  *Example*: In step 4, red cards at positions 5 and 6 (BOTH_RIGHT) were moved to 4 and 5.  
- **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves]  
  *Example*: In step 6, red cards at positions 3 and 5 (SPLIT) were moved to 3 and 5 (conflict, but inferred as SPLIT).

### **K3 (Green)**
- **BOTH_LEFT**: Move both green cards to positions 1 and 2, shifting the rest of the queue right and moving the original first card to the end.  
  *Example*: In step 1, green cards at positions 2 and 3 (BOTH_LEFT) were moved to 1 and 2, with R19 moved to the end.  
- **BOTH_RIGHT**: Move both green cards to positions 5 and 6, shifting the rest of the queue left and moving the original last card to the front.  
  *Example*: In step 5, green cards at positions 1 and 2 (BOTH_LEFT) were moved to 1 and 6 (conflict, but inferred as BOTH_LEFT).  
- **SPLIT**: [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves]  
  *Example*: In step 3, green cards at positions 1 and 2 (BOTH_LEFT) were moved to 1 and 6 (conflict, but inferred as SPLIT).

## Unresolved Cases
- **K1 BOTH_LEFT**: No explicit example provided.  
- **K2 SPLIT**: No explicit example provided.  
- **K3 BOTH_RIGHT**: No explicit example provided.  

## Notes
- Rules are inferred from observed steps in trajectory H08.  
- Conflicts or ambiguities may arise due to limited data.  
- The terminal reward (0) indicates the goal was not achieved within the budget.

## Workflow
1. For **BOTH_LEFT**/**BOTH_RIGHT** cases, apply key-specific movement rules directly.  
2. For **SPLIT** cases, delegate to [reuse skill: card-halves-rearrangement | when: split case | provides: move cards between halves] to handle cross-half card swapping.  
3. Ensure all movements preserve the six-card queue order and respect the color-specific rules for K1 (Blue), K2 (Red), and K3 (Green).

## Constraints / Guardrails
- Only handles **BOTH_LEFT**, **BOTH_RIGHT**, and **SPLIT** cases for K1, K2, K3.  
- **SPLIT** cases must use the shared `card-halves-rearrangement` skill for cross-half movement.  
- Does not support unobserved cases or conflicts beyond inferred resolutions.  
- Assumes the shared skill correctly implements the split-case movement logic as defined in its documentation.
