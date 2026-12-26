---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Connections and Comparison Logic

Valve effects apply only to its designated tanks:
- V1: A and B
- V2: B and C
- V3: C and D

Comparison logic must be applied only between the valve's connected tanks. For example, V1's effect depends on comparison between A and B, not other tanks. Always verify that changes are applied only to the valve's explicitly connected tanks.

### Valve Activation Rules
- Only modify tanks explicitly connected to the activated valve (V1: A/B, V2: B/C, V3: C/D)
- Do not alter tanks outside the valve's assigned pair

### Tank Comparison Logic
1. Compare left and right tanks of the valve's pair:
   - LOW (left < right): increase right tank by 1
   - EQUAL (left = right): no change
   - HIGH (left > right): increase left tank by 1
2. Apply changes simultaneously to both tanks in the pair
3. Clamp all tank values to ≥ 0 after updates

### Validation Steps
- Validate that all tanks receive consistent changes per valve rule. If discrepancies exist, re-evaluate the valve's comparison state.
- Track progress toward each tank's goal. Stop valve operations once a tank reaches its target level.

### Valve Effect Rules
When a valve opens:
- If left tank > right (HIGH): left tank decreases by 1, right increases by 1
- If left tank < right (LOW): left tank increases by 1, right decreases by 1
- If equal (EQUAL): both tanks remain unchanged

### Sequential Application
Apply valves in order: V1 → V2 → V3 → V2 → V1 → V3 → V1
Reuse valves for fine-tuning after initial adjustments

### Success Patterns
- Reuse valves for corrections (e.g., V2 twice for B/C)
- Alternate valves for incremental adjustments (A/B → B/C → C/D)
- Prioritize valve selection based on comparison state

Use valves in this order: V3 (C/D) → V1 (A/B) → V2 (B/C) to balance adjustments. Always check tank comparisons before applying valve effects. If a tank's level would drop below zero, set it to zero.
