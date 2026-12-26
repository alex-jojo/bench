---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Scope
Only tanks connected to the opened valve may change:
- **V1:** A and B
- **V2:** B and C
- **V3:** C and D
Non-connected tanks must remain unchanged during the action.

### Comparison-Based Change Logic
Valve effects depend on pre-action comparisons between connected tanks:
- **HIGH (left > right):** Decrease left by 1, increase right by 1
- **EQUAL (left == right):** No change
- **LOW (left < right):** Increase left by 1, decrease right by 1
Changes must strictly follow this pattern for the connected tanks only.

### Valve-Specific Adjustment Patterns
- **V1 (A-B):** When A is HIGH compared to B, B increases by 1. When A is LOW, B decreases by 1.
- **V2 (B-C):** When B is HIGH compared to C, B decreases by 1, C increases by 1. When B is LOW, B increases by 1, C decreases by 1.
- **V3 (C-D):** When C is HIGH compared to D, C decreases by 1, D increases by 1. When C is LOW, C increases by 1, D decreases by 1.

### Zero Floor Constraint Enforcement
After any valve action, water levels must not drop below zero. If a change would result in a negative value, set it to zero. This applies to all tanks, even if they are not directly modified by the valve action.

### Evaluation Steps
1. **Evaluate tank comparisons first**: Before applying a valve's effect, explicitly compare its connected tanks (e.g., for V2, compare B vs C). Use HIGH, EQUAL, or LOW to determine the trigger condition.
2. **Apply predefined changes**: Each valve has fixed adjustments for each comparison state. For example, V2 when B is HIGH decreases B by 1 and increases C by 1.
3. **Special handling for EQUAL**: Valves may have unique effects when connected tanks are equal (e.g., V3 increasing A when C=D). Always check for this condition.
4. **Leverage repetition**: If conditions remain stable (e.g., B stays HIGH vs C), repeated valve actions produce cumulative changes (e.g., +1 to C per V2 activation).

### Iterative Valve Adjustments
Repeated valve operations can incrementally adjust target tanks when direct comparisons are not optimal. For example, using V1 multiple times to gradually balance A/B and B/D levels. Repeated actions on the same valve in the same comparison state produce cumulative changes (e.g., V2 used thrice to reduce B by 3).

### Compensating for Side Effects
Monitor unintended changes from valve actions and use follow-up operations to correct imbalances. For example, if V3 lowers A, use V1 to adjust A/B levels afterward. Valve actions may indirectly affect non-connected tanks (e.g., V2 affecting A). Document these as potential tools for multi-tank adjustments.

### Proven Success Patterns
- **Alternating Valves**: Use V2 (B/C) and V3 (C/D) alternately for precise control of non-overlapping tank groups
- **Repeated Valve Use**: Apply the same valve multiple times for gradual adjustments (e.g., V2 twice to decrement B by 2)
- **Indirect Effects**: Always verify all four tanks post-action, as valve actions may impact tanks outside their assigned pair (e.g., V2 affecting A).

### Budget Efficiency Constraint
Prioritize valve sequences that directly reduce discrepancies in target tanks. Steps that do not progress toward the goal state within the 4-step budget are invalid.
