---
name: state-prediction-q09-h07
description: |
  Skill that delegates split-position movement rules to the shared atomic skill for K1/K2/K3
---

### Skill:  
**Rule**: When pressing a key associated with a color in split positions, delegate to the shared skill for position-state movement.

### Applicability:  
- **Split Case**: Only applies when both cards of the color (e.g., K1 for R, K2 for B, K3 for G) are in split positions (one in left half, one in right half).  
- **Example**: In trajectory H07, pressing K2 (B) when B cards were in split positions (B15 at position 3, B53 at position 6) triggered the shared skill's movement rule, moving B53 to position 1.  

### Unresolved Cases:  
- **BOTH_LEFT/BOTH_RIGHT**: Not supported by evidence in this skill's trajectory.  
- **Ambiguity in Movement**: The exact mechanism is not fully defined, but the observed effect aligns with moving the right card to the left half.  

### Evidence:  
- **Trajectory H07**: Steps involving split positions (e.g., K2 in step 1, K3 in step 2) demonstrate the rule's effectiveness in progressing toward the goal.  
- **Terminal Reward**: The sequence successfully reaches the goal within the budget, validating the rule's applicability.  

[reuse skill: card-position-state-and-movement | when: split positions | provides: position-state movement rules]

This skill is supported by the trajectory but does not rule out alternative explanations for the observed effects.
