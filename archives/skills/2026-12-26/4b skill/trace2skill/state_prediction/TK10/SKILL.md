---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. **Identify Valve**: Select the specified valve (V1/V2/V3) based on tank relationships (V1: A/B, V2: B/C, V3: C/D)
2. **Determine Comparison Case**: Compare tanks affected by the valve (HIGH if left > right, EQUAL if equal, LOW if left < right)
3. **Apply Delta**: Use pre-defined delta changes for the valve and case (e.g., V2 in EQUAL case increases B and C by 1)
4. **Update Tanks**: Apply changes simultaneously, clamping to zero if negative
5. **Validate**: Ensure delta vector matches rules[action][comparison_case] and no tank is modified outside the valve's assigned pair
6. **Track Valve Usage**: Each valve must be opened exactly once per task; reuse is prohibited

### Valve Sequence
- Prioritize V3 → V2 → V3 → V1 for systematic adjustments

Transition Rule Evidence## Reference: Transition Rule Evidence
See Transition Rule Evidence for detailed examples of valve behavior based on comparison cases.

## Reference: Comparison Case Examples
- HIGH: A > B → V1 increases A, V2 increases B
- EQUAL: B = C → V2 adjusts B and C
- LOW: C < D → V3 increases C and D
