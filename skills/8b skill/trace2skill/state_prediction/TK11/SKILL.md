# Complete skill directory

## File SKILL.md

---
name: tk11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Valve Connections
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Comparison Case Determination
1. For V1: Compare A vs B
2. For V2: Compare B vs C
3. For V3: Compare C vs D
Use HIGH (left > right), EQUAL (match), or LOW (left < right) to select delta vectors.

### Delta Vector Application
1. Identify the specified valve (V1/V2/V3)
2. Compare tank levels to determine HIGH/EQUAL/LOW
3. Apply pre-defined delta vectors:
   - V1-EQUAL: [-1, +1, 0, 0]
   - V1-LOW: [+1, -1, 0, 0]
   - V2-HIGH: [0, 0, 0, -1]
   - V2-EQUAL: [-1, -1, -1, +1]
   - V2-LOW: [+1, +1, -1, 0]
   - V3-EQUAL: [0, -1, -1, 0]
   - V3-HIGH: [0, -1, +1, -1]
   - V3-LOW: [0, +1, -1, +1]
4. Apply delta to all tanks simultaneously
5. Clamp values to ≥0 using max(0, value)

### Delta Consistency Check
Verify deltas only modify assigned tanks (e.g., V1 modifies A/B). Unintended changes indicate misaligned vectors.

### Budget Efficiency
Prioritize valves directly addressing goal discrepancies (e.g., use V1 for A/B adjustments). Avoid indirect effects on distant tanks unless necessary.

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples.


## File references/transition-rule-evidence.md

## Transition Rule Evidence
### V1 Examples
- A < B: [2,5,6,4] → [3,4,6,5] (delta +1,-1,0,+1)
- A > B: [4,2,6,7] → [4,3,6,7] (delta 0,+1,0,0)
### V2 Examples
- B < C: [4,3,6,6] → [4,2,6,7] (delta 0,-1,0,+1)
### V3 Examples
- C < D: [5,4,3,6] → [5,4,3,7] (delta 0,0,0,+1)
Always verify delta vectors match valve assignments and comparison cases.

