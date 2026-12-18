---
name: state-prediction-q10-h18
description: |
  Applies position case detection and key-specific rearrangement rules for K2 (Blue) and K3 (Red) using shared logic
---

## Skill: Applies Position Case Rules for K2 and K3

### Purpose
Executes rearrangement actions for K2 (Blue) and K3 (Red) by leveraging shared position case detection and transformation logic.

### When to Use
- When applying K2 or K3 press actions
- When the target color's cards are in BOTH_LEFT, SPLIT, or BOTH_RIGHT configurations

### Inputs / Expected Context
- Current queue state with six distinct card IDs
- Target key (K2 for Blue, K3 for Red)
- Predefined position case rules from the shared skill

### Workflow
1. **Detect and Transform**: Use [reuse skill: position-case-detection-and-rearrangement | when: position case detection | provides: case classification] to identify BOTH_LEFT/SPLIT/BOTH_RIGHT for the target color and apply key-specific transformation rules for K2 or K3.
2. **Validate Execution**: Confirm the shared skill's output matches documented behavior for K2/B or K3/R, including unchanged queues consuming one action.

### Verification
- Confirm transformations match shared skill's documented behavior
- Validate that unchanged queues still consume one action (per problem constraints)

### Constraints / Guardrails
- Relies on shared skill's consistent case classification within instances
- Handles unresolved cases by following shared skill's guidance for ambiguity
- Maintains the requirement that same key/case pairs use identical rules

### Output
- Modified queue state after applying K2 or K3 press action based on position cases
