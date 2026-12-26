---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Core Workflow
1. **Valve Identification**: V1=A/B, V2=B/C, V3=C/D. Only the specified valve opens exactly once.
2. **Comparison Case**: Determine HIGH/EQUAL/LOW between valve's assigned tanks using the original [A, B, C, D] state:
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
3. **Delta Application**: Retrieve rules[action][comparison_case] for simultaneous [A, B, C, D] updates. Apply next_state[i] = max(0, before[i] + delta[i])

### Validation Requirements
- **Single Valve Activation**: Ensure only one valve opens per action
- **Delta Scope**: Changes affect only the valve's connected tanks (V1: A/B, V2: B/C, V3: C/D)
- **Clamping**: Set all negative results to 0
- **Comparison Recheck**: Use original before state for case determination

### Strategic Patterns
- **Prioritize Discrepancies**: Address valves with largest level differences first
- **Iterative Adjustments**: Reapply valves in identical conditions for controlled changes
- **Sequential Alignment**: Balance directly connected tanks before indirect ones
- **Delta Verification**: Confirm changes align with tank relationships (e.g., EQUAL cases maintain proportional changes)

### Checklist
1. Verify single valve activation
2. Confirm comparison case using original state
3. Apply delta vector to all four tanks simultaneously
4. Clamp negative values to 0
5. Validate delta scope matches valve connections
