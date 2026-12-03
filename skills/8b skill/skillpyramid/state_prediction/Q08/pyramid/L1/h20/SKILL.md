---
name: state-prediction-q08-h20
description: |
  Skill: Apply color-specific rearrangement rules using position-case detection
---

### Skill: Apply Color-Specific Rearrangement Rules Using Position-Case Detection

**Supported Rules:**  
- **K3 (B)**: Uses position-case detection to move cards according to SPLIT/BOTH_LEFT/BOTH_RIGHT logic.  
- **K1 (G)**: Uses position-case detection to move cards according to SPLIT/BOTH_LEFT/BOTH_RIGHT logic.  
- **K2 (R)**: Uses position-case detection to move cards according to SPLIT/BOTH_LEFT/BOTH_RIGHT logic.  

**Applicability:**  
- These rules apply when the color’s cards are in **BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT** configurations.  
- The position-case detection and movement logic is delegated to a reusable component.  

**Unresolved Cases:**  
- **K1 (G)**, **K2 (R)**, and **K3 (B)** in **BOTH_LEFT/BOTH_RIGHT** cases remain untested in this trajectory.  

**Evidence:**  
- The terminal reward (reward=1) confirms the sequence of key presses achieved the goal, validating the rules observed in the steps.  
- Failed transitions (e.g., unchanged queues) are not present in this trajectory, so their implications remain untested.  

**Caveats:**  
- The rules are derived from a single trajectory and may not generalize to all scenarios.  
- The exact rearrangement logic for **BOTH_LEFT/BOTH_RIGHT** cases remains speculative.  

**Workflow:**  
1. **Detect Position Case**: Use [reuse skill: detect-position-case-and-move | when: color and key | provides: position-case detection and movement] to determine the cards’ configuration.  
2. **Apply Movement**: The reusable skill handles the specific movement logic for each key-color pair (K1=G, K2=R, K3=B).  

**Verification:**  
- Confirm the movement aligns with the detected position case.  
- Ensure the queue state reflects the applied rearrangement.  

**Constraints / Guardrails:**  
- Assumes exactly two cards of the target color exist in the queue.  
- Movement rules are task-specific and must be customized for each color/key pair.

## Output
- Updated queue state after applying the position-case-specific movement.
