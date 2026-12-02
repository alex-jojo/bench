---
name: state-prediction-q07-h16
description: |
  Skill: Card Rearrangement Rules for K1 and K2 in Instance Q07 with Color-Position Case Handling
---

### Skill: Card Rearrangement Rules for K1 and K2 in Instance Q07

**Supported Rules:**

1. **K1 (Color B):**  
   - **Case:** *Split* (one B card in left half, one in right half).  
     **Effect:** Pressing K1 moves both B cards to the right half.  
     **Evidence:** In trajectory H16, pressing K1 when B cards were in positions 3 (left) and 6 (right) resulted in both B cards being in positions 5 and 6 (right).  

2. **K2 (Color R):**  
   - **Case:** *Both Left* (both R cards in left half).  
     **Effect:** Pressing K2 moves one R card to the right half, creating a *Split* configuration.  
     **Evidence:** In step 2 of H16, pressing K2 when R cards were in positions 1 and 2 (both left) resulted in positions 2 (left) and 5 (right).  
   - **Case:** *Split* (one R card in left half, one in right half).  
     **Effect:** Pressing K2 moves one R card to the left half, creating *Both Left* configuration.  
     **Evidence:** In step 3 of H16, pressing K2 when R cards were in positions 2 (left) and 5 (right) resulted in positions 1 and 3 (both left).  

**Unresolved Cases:**  
- **K1 (Color B):** Behavior when both B cards are initially in the right half (positions 4–6) is untested.  
- **K2 (Color R):** Behavior when both R cards are initially in the right half (positions 4–6) is untested.  

**Applicability:**  
These rules apply to the observed cases in trajectory H16. Other scenarios (e.g., both cards in left/right halves for K1 or K2) require further testing.  

**Note:** The terminal reward of 0 indicates the goal was not achieved within the budget, but the steps provide evidence of the keys’ effects.

## Workflow
1. [reuse skill: color-position-case-handling | when: determining color card positions | provides: case classification and transformation]  
2. For K1 (Color B):  
   - If case is *Split*, press K1 to move both B cards to the right half.  
   - If case is *Both Left* or *Both Right*, apply color-specific rules (untested).  
3. For K2 (Color R):  
   - If case is *Both Left*, press K2 to move one R card to the right half.  
   - If case is *Split*, press K2 to move one R card to the left half.  
   - If case is *Both Right*, apply color-specific rules (untested).  

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.  
- Relies on color-position-case-handling for case classification.
