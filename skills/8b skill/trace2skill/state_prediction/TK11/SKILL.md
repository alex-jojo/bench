---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments & Comparison
- V1: A/B (compare A vs B)
- V2: B/C (compare B vs C)
- V3: C/D (compare C vs D)
Always verify these connections before applying changes.

### Delta Vector Application
1. For the opened valve, determine HIGH/EQUAL/LOW based on left > right/match/left < right
2. Apply changes only to the valve's assigned tanks (e.g., B/C for V2)
3. Use predefined vectors:
   - V1: HIGH → [1, -1, 0, 0], EQUAL → [-1, +1, 0, 0], LOW → [-1, +1, 0, 0]
   - V2: HIGH → [0, -1, +1, 0], EQUAL → [0, 0, 0, 0], LOW → [+1, -1, 0, 0]
   - V3: HIGH → [0, 0, -1, +1], EQUAL → [0, 0, 0, 0], LOW → [0, 0, +1, -1]
4. Apply deltas simultaneously to all four tanks in [A,B,C,D] order
5. Set any negative result to zero

### Core Procedure
1. **Identify valve**: V1 (A/B), V2 (B/C), V3 (C/D)
2. **Compare tanks**: Use before-state values to determine HIGH (left > right), EQUAL, or LOW (left < right)
3. **Apply delta**: Use rules[action][comparison_case] for simultaneous [A,B,C,D] updates
4. **Cap at zero**: next_state[i] = max(0, before[i] + delta[i])

### Key Workflow
1. **Identify the valve** (V1/V2/V3) and compare connected tanks (A/B for V1, B/C for V2, C/D for V3) using HIGH/EQUAL/LOW.
2. **Fetch delta vector** from rules[action][comparison_case] for exact per-tank changes.
3. **Apply deltas simultaneously** to all four tanks ([A, B, C, D]) with next_state[i] = max(0, before[i] + delta[i]).
4. **Validate** results: ensure no tank drops below zero and verify consistency with comparison logic.

### Sequential Valve Adjustment
Systematically address imbalances by opening valves in sequence (V3 → V2 → V1 → V1), correcting one or two tanks per step. Reopen valves for fine-tuning when initial adjustments fall short.

### Budget Efficiency Tip
Prioritize steps that directly address goal tank levels (e.g., fix B/C for V2) to avoid exhausting the budget.

### Reversal & Efficiency
- **Reversal Strategy**: Reopen the same valve to undo changes if a failed attempt occurs (valid for reversible deltas).
- **Budget Efficiency**: Prioritize valves with largest discrepancies or enabling reversal of prior changes. Use same valve twice if needed.
