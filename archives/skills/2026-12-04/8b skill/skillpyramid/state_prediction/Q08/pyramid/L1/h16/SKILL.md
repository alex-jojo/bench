---
name: state-prediction-q08-h16
description: |
  Skill: Card Rearrangement Rules for K1, K2, K3 with position-case delegation
---

## Skill: Card Rearrangement Rules for K1, K2, K3 with position-case delegation

### Supported Rules
- **K2 (R)**:  
  - **SPLIT**: Move both R cards to the left half.  
    - *Example*: Step 1 (R at 1 and 4 → after press, R at 1 and 3). Step 3 (R at 3 and 4 → after press, R at 2 and 3).  
  - **BOTH_LEFT**: No observed effect; untested.  

- **K3 (B)**:  
  - **BOTH_LEFT**: Move the right B card to the right half.  
    - *Example*: Step 5 (B at 1 and 2 → after press, B at 1 and 6).  
  - **SPLIT**: Move both B cards to the left half.  
    - *Example*: Step 6 (B at 1 and 6 → after press, B at 1 and 2).  

- **K1 (G)**:  
  - **SPLIT**: Move the left G card to the right half.  
    - *Example*: Step 4 (G at 4 and 6 → after press, G at 5 and 6).  
  - **Inconsistent Case**: Step 2 (G at 2 and 5 → no change in G positions). This may indicate an untested rule or alternative behavior.  

### Unresolved Cases
- **K1 (G) SPLIT**: Step 2 shows no change in G positions despite SPLIT, contradicting the general rule. This could be due to overlapping card swaps or an exception not observed in other steps.  
- **K2 (R) BOTH_LEFT**: No explicit case tested; rules apply only to SPLIT.  

### Observations
- The trajectory ends without reaching the goal (reward 0), suggesting the rules may not suffice for the target configuration.  
- All transitions are valid (no invalid moves), but the final queue differs from the goal.  

## Workflow
1. [reuse skill: detect-position-case-and-move | when: color and key pair detected | provides: position-case detection and movement]  
2. Apply key-specific movement rules based on detected position case:  
   - **K2 (R)**: Move both R cards to the left half for SPLIT.  
   - **K3 (B)**: Move right B card to right half for BOTH_LEFT; move both B cards to left half for SPLIT.  
   - **K1 (G)**: Move left G card to right half for SPLIT.  

## Verification
- Confirm the movement aligns with the detected position case and key-specific rules.  
- Ensure the queue state reflects the applied rearrangement.  

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.  
- Movement rules are task-specific and must be customized for each color/key pair.  

## Output
- Updated queue state after applying position-case detection and key-specific movement rules.
