---
name: state-prediction-q07-h10
description: |
  Applies color-specific card rearrangement rules after determining position cases using color-position-case-handling
---

### Skill: Card Rearrangement Rules for K1, K2, and K3

**Supported Rules:**
- **K1 (B) - BOTH_LEFT**: Shift both cards to the right by one position.  
  *Observed in Trajectory H10, Steps 2 and 3.*  
  - *Before*: B cards at positions 1–2 → *After*: shifted to 2–3.  
  - *Before*: B cards at positions 2–3 → *After*: shifted to 3–4.  

- **K2 (R) - SPLIT**: Move the left card to the right half (positions 4–6).  
  *Observed in Trajectory H10, Steps 1 and 6.*  
  - *Before*: R cards split (e.g., positions 3 and 6) → *After*: left card (position 3) moves to position 4.  
  - *Before*: R cards split (positions 3 and 4) → *After*: left card (position 3) moves to position 5.  

- **K3 (G) - SPLIT**: No change.  
  *Observed in Trajectory H10, Step 4.*  
  - *Before*: G cards split (positions 1 and 5) → *After*: queue remains unchanged.  

**Unresolved Cases:**  
- **K1 (B) - BOTH_RIGHT**: Unclear effect (e.g., Step 5, where B cards at positions 4–6 shifted to 2–6).  
- **K2 (R) - BOTH_LEFT or BOTH_RIGHT**: No observed examples.  
- **K3 (G) - BOTH_LEFT/BOTH_RIGHT**: No observed examples.  

**Applicability:**  
These rules apply to the observed cases in Trajectory H10. Other scenarios require further testing.  

**Note:** The terminal reward of 0 indicates the goal was not achieved within the budget, but the recorded steps provide evidence of key effects.

## Workflow
1. [reuse skill: color-position-case-handling | when: determining color cases | provides: position case classification and transformation]  
2. Based on the classified case and inspection_colors mapping:  
   - For K1 (B): Apply BOTH_LEFT shift if case is BOTH_LEFT, otherwise apply unresolved rules.  
   - For K2 (R): Apply SPLIT transformation if case is SPLIT, otherwise apply unresolved rules.  
   - For K3 (G): Apply no change if case is SPLIT, otherwise apply unresolved rules.  

## Verification
- Confirm the case classification matches the observed card positions via color-position-case-handling.  
- Validate the transformation aligns with the expected rules for the color and case.  

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.  
- Relies on color-position-case-handling for case detection and transformation logic.  

## Output
- Updated queue state after applying the transformation based on the color and case.
