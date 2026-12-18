---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments & Connections
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

Deltas **only** modify connected tanks (e.g., V3 affects C/D only). Comparison cases use connected tanks (e.g., V3 uses C/D levels). Never alter unconnected tanks.

### Comparison Case Validation
1. For V1 (A/B): Compare A vs B - HIGH (A>B), EQUAL, or LOW (A<B)
2. For V2 (B/C): Compare B vs C - HIGH (B>C), EQUAL, or LOW (B<C)
3. For V3 (C/D): Compare C vs D - HIGH (C>D), EQUAL, or LOW (C<D)

### Delta Application
Apply vectors from [transition-rule-evidence.md](#transition-rule-evidence). Verify:
- V1's HIGH case increases B, LOW decreases B
- V2's HIGH case increases C, LOW decreases C
- V3's HIGH case increases D, LOW decreases D

### Valve Selection Based on Comparison Case
Always match the valve to the comparison case between its assigned tanks:
- For LOW (left < right): select the valve that can reduce the left tank
- For EQUAL: select the valve that maintains balance
- For HIGH: select the valve that can lower the right tank

### Delta Vector Application
- Use rules[action][comparison_case] for pre-defined delta vectors.
- Apply same vector to all four tanks [A, B, C, D] simultaneously: next_state[i] = max(0, before[i] + delta[i]).

### HIGH Case Prioritization
- Open HIGH case valves first to systematically reduce higher tanks and increase lower tanks
- This enables targeted reduction of excess levels while maintaining balance

### Iterative Adjustment
- Repeatedly apply same valve with changing comparison cases
- Monitor evolving comparisons (LOW → EQUAL → HIGH) for precise adjustments
- Use sequential valve actions (e.g., V2 then V3) for controlled progress

### Validation Checks
1. Validate delta ranges: Ensure all tank changes adhere to -1, 0, or +1
2. Recheck valve-assigned tank relationships (HIGH/EQUAL/LOW) before applying delta vectors
3. Enforce delta consistency: Record and reuse delta vectors for identical valve-comparison pairs across steps

### Zero-Limit Enforcement
- After applying deltas, set all tank levels to 0 if negative
- Final states must match [A, B, C, D] order with non-negative integers


## Transition rules

## Iterative Valve Strategy
- Repeated valve operations enable gradual adjustments (e.g., reduce B via V1 or increase D via V3).
- Prioritize valves connecting tanks with largest discrepancies from goal (e.g., target V3 for rapid D increases).