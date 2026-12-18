---
name: state-prediction-q10-h02
description: |
  Skill: Delegate key-specific rearrangement to position-case-detection-and-rearrangement for position case detection and transformation
---

## Skill: Delegate Key-Specific Rearrangement

### Workflow
[reuse skill: position-case-detection-and-rearrangement | when: K1, K2, or K3 press | provides: position case detection and key-specific transformation]

1. **Trigger Position Case Detection**: Activate the shared detection logic to classify the target color's cards as BOTH_LEFT, SPLIT, or BOTH_RIGHT.
2. **Execute Key-Specific Transformation**: Leverage the shared skill's predefined rules for the key (K1/G, K2/B, or K3/R) and detected case to compute the new queue order.
3. **Confirm Queue Update**: Verify the queue reflects the transformation per the shared skill's output.

### Verification
- Validate the queue matches the expected transformation pattern from the shared skill's logic
- Ensure consistency with the documented rules for K1, K2, and K3

### Constraints / Guardrails
- Relies on consistent rules within an instance as defined in the shared skill
- Requires additional observations for unresolved cases (e.g., K2 SPLIT)
- Maintains deterministic behavior for the same key-case pair within an instance

### Evidence
- **Trajectory H02**:  
  - K2 (B) in BOTH_RIGHT → moved left B to front.  
  - K3 (R) in SPLIT → shifted left R right, right R moved.  
  - K1 (G) in BOTH_LEFT → shifted G cards right; in SPLIT → moved left G to front.  
- **Terminal Reward**: 0 (goal not achieved within budget).
