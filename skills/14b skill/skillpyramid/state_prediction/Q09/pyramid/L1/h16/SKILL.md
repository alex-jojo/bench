---
name: state-prediction-q09-h16
description: |
  Skill for Instance Q09
---

# Skill for Instance Q09

## Purpose
Predict queue rearrangements based on observed rules for K1, K2, and K3 color inspections in Instance Q09.

## When to Use
Triggered during queue manipulation tasks for Instance Q09 where color-specific rearrangement rules apply.

## Inputs / Expected Context
- A queue of six distinct cards with colors R, B, G (each appearing twice)
- Inspection color assignments: K1=R, K2=B, K3=G
- Observed state of card positions (1–6) and branch classification (BOTH_LEFT, SPLIT, BOTH_RIGHT)

## Workflow
### K1 (Red) Rules
- **BOTH_LEFT**: Swap positions 3 and 6.  
  *(Observed in step 7: G14 and G16 swapped positions 3 and 6.)*  
- **SPLIT**: Move the left Red card (positions 1–3) to position 3.  
  *(Observed in step 2: R89 moved from position 2 to 3.)*  
- **BOTH_RIGHT**: Move Red cards from positions 4 and 6 to positions 3 and 5.  
  *(Observed in step 4: R46 and R89 moved from positions 4 and 6 to 3 and 5.)*  

### K2 (Blue) Rules
- **SPLIT**: Move the left Blue card (positions 1–3) to position 5.  
  *(Observed in step 5: B82 moved from position 1 to 5.)*  
- **BOTH_RIGHT**: Swap positions 1 and 2.  
  *(Observed in step 6: R89 and R46 swapped positions 1 and 2.)*  
  *(Note: Step 8 contradicts this, suggesting possible variability or missing data.)*  

### K3 (Green) Rules
- **BOTH_LEFT**: Swap positions 1 and 5, and move Green cards to positions 3 and 4.  
  *(Observed in step 1: B82 moved to position 1, G14 and G16 moved to 3 and 4.)*  
- **SPLIT**: [reuse skill: k3-green-split-rearrangement | when: split green cards | provides: move left green to 4 and right green to 6]
- **BOTH_RIGHT**: Unobserved in this trajectory.  

## Verification
- Confirm step-by-step alignment with observed rules (e.g., position swaps, card movements)
- Validate terminal reward status (0 in this case) against goal completion
- Resolve inconsistencies in K2 (Blue) BOTH_RIGHT behavior with additional observations

## Constraints / Guardrails
- K2 (Blue) BOTH_RIGHT rule may have conflicting implementations
- K3 (Green) BOTH_RIGHT behavior is unverified and requires further data
- Only applicable to Instance Q09; rules may differ across instances

## Output
Predicted queue state after applying color-specific rearrangement rules, with explicit reuse of atomic operations where applicable
