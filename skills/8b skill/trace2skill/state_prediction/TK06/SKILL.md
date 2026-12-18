# Complete skill directory

## File SKILL.md

---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

### Step-by-step Procedure
1. **Identify the valve**: V1 (A-B), V2 (B-C), V3 (C-D)
2. **Determine comparison_case**: Compare left tank level vs right tank level of connected tanks (e.g., A vs B for V1)
   - HIGH: left > right
   - EQUAL: left == right
   - LOW: left < right
3. **Apply delta vector**: Use pre-defined changes for the valve and comparison_case
4. **Simultaneous updates**: Adjust all four tanks ([A, B, C, D]) with the same delta vector
5. **Clamping**: Set all levels ≥ 0

### Delta Application
- Apply changes simultaneously to all four tanks: next_state[i] = max(0, before[i] + delta[i])
- **EQUAL**: Deltas may indirectly affect non-connected tanks (e.g., V2's EQUAL case increased tank A)
- **HIGH**: Typically increases left tank (e.g., V1's HIGH case raises A)
- **LOW**: Usually boosts right tank (e.g., V3's LOW case raises D)

### Key Strategies
- **Valve Prioritization**: Target valves connecting tanks with largest imbalance (e.g., use V3 when C < D to directly reduce D)
- **Iterative Adjustments**: Repeated valve openings refine levels (e.g., use V2 multiple times to incrementally adjust C when B > C)
- **Equal-State Leverage**: Modify non-connected tanks via EQUAL states (e.g., raise A when B/C are equal)
- **Zero-Net Validation**: Confirm no-op transitions (e.g., V2 on [3,10,3,1]) validate delta vectors
- **Sequential Operations**: Use multiple valve actions for complex imbalances (e.g., apply V3 twice to gradually adjust B and D)

#### Critical Notes
- Avoid V1 in HIGH cases when A is at target (A = goal). Opening V1 increases A by 1, risking overshoot.
- Monitor indirect B changes when using V3 in LOW cases (C < D). V3's delta may raise B by 1 despite targeting C/D.
- Prioritize V2 in HIGH cases for overfilled C. V2 directly reduces C when C > D, achieving decrements without side effects.
- When a tank fails to reach target, check if other valves can affect it. For example, V3's EQUAL case ([+1,0,0,0]) only modifies A, requiring alternative valves or repeated operations for D adjustments.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

## Comparison Case Examples
- **HIGH**: A=5, B=3 → V1 HIGH → delta=[+1, -1, 0, 0]
- **EQUAL**: B=4, C=4 → V2 EQUAL → delta=[0, 0, +1, +1]
- **LOW**: C=2, D=5 → V3 LOW → delta=[+1, +1, -1, 0]

