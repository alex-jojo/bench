---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1**: A & B
- **V2**: B & C
- **V3**: C & D

### Comparison Logic
Valves modify only their assigned tanks based on pre-action comparisons:
1. For V1: Compare A vs B
2. For V2: Compare B vs C
3. For V3: Compare C vs D

**Critical Rule**: Changes apply only to assigned tanks. Unintended modifications to other tanks indicate a rule violation.

### Comparison-Based Effects
- **HIGH** (left > right): increase right tank by 1
- **EQUAL** (left = right): no change
- **LOW** (left < right): decrease left tank by 1

### Fixed Valve Effects
- **V1**: A+1, B-1 (if B < A)
- **V2**: B-1, C-1 (always reduces C by 1)
- **V3**: C-1, D+1 (always reduces C by 1)

### Sequential Validation
Before applying any valve change:
1. Confirm the valve's target tanks
2. Check current levels of all four tanks
3. Apply changes simultaneously to connected tanks only
4. Clamp all values at 0 if negative

### Valve Operation Constraints
- Only the specified valve opens exactly once. Repeated openings are invalid.
- Valve effects depend on tank comparisons (HIGH/EQUAL/LOW) between connected tanks, not absolute values.

### Goal Alignment Check
After applying changes, validate all four tanks (A, B, C, D) against the goal. Partial matches are insufficient; all must meet exact values.

### Key Strategies
1. **Compare connected tanks** before valve action: Use HIGH/EQUAL/LOW to determine direction of change
2. **Iterative adjustments**: Repeated valve openings refine levels gradually
3. **Prioritize valves** based on target tank needs (e.g., V3 for adjusting D)

### Valve Sequencing Strategy
Use V1/V2/V3 in order to incrementally adjust target tanks (A→B→C→D). Prioritize valves that directly affect the tank with the highest discrepancy.

### Equal State Optimization
When tanks are equal (A=B, B=C, C=D), valve effects are predictable. Use this state for precise adjustments.

### Cross-Tank Monitoring
Always check all four tanks after valve activation. Valve effects may indirectly alter non-target tanks (e.g., V1 affects C/D).

### Best Practices
1. **Fixed Valve Effects**: Use valves with consistent, predictable impacts (e.g., V2 increases B, decreases C) for direct adjustments.
2. **Iterative Applications**: Apply the same valve repeatedly for gradual changes (e.g., V3 reduces A, increases D incrementally).
3. **Prioritize High-Discrepancy Tanks**: Target valves affecting tanks with large initial gaps (e.g., V3 for A/D imbalances) to minimize steps.

### Transition Rule Evidence
- **HIGH state**: Valve increases the left tank, decreases the right (e.g., V2 raises B, lowers C).
- **LOW state**: Valve decreases the left tank, increases the right (e.g., V3 lowers C, raises D).
- **EQUAL state**: No change (valve has no effect).

⚠️ Never assume EQUAL states; always verify with the before state.

### Valve Prioritization
Focus on valves connecting tanks with largest gaps between current and target states
