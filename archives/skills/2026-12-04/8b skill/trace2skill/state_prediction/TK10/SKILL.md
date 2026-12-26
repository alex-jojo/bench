# Complete skill directory

## File SKILL.md

---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Scope & Confinement
Valves only modify their directly connected tanks. For V1 (A-B), V2 (B-C), V3 (C-D): check only the two tanks linked to the valve. Never alter unassigned tanks. Altered tanks must be explicitly linked to the valve's function.

#### Critical Warning
Altering non-connected tanks (e.g. V1 affecting D) is forbidden. All changes must originate from the valve's direct tank connections.

### Comparison-Driven Changes
When opening a valve:
1. Compare assigned tanks (V1: A vs B, V2: B vs C, V3: C vs D)
2. Apply the following rules:
   - If left > right: left decreases by 1, right increases by 1
   - If equal: no change
   - If left < right: left increases by 1, right decreases by 1
3. Apply changes simultaneously to both tanks only
4. Always verify comparisons before adjustments

### Valve Effect Rules
1. **V1 (A-B)**: If A > B → A-1,B+1; if A < B → A+1,B-1; if equal → no change
2. **V2 (B-C)**: If B > C → B-1,C+1; if B < C → B+1,C-1; if equal → no change
3. **V3 (C-D)**: If C > D → C-1,D+1; if C < D → C+1,D-1; if equal → no change

### Valve Comparison Dependency
Changes propagate through tank relationships: V1's effect on A/B affects C/D via B/C comparison rules. Always verify all four tanks' levels after applying changes, even if only one valve was activated.

### Budget Optimization
Prioritize valve openings that address the most imbalanced tank pairs first. Focus steps that directly address goal discrepancies to avoid overspending.

### Valve Impact Checklist
1. For each valve, apply its full four-tank change rule simultaneously
2. Check all four tanks (A-D) for each valve operation
3. Evaluate valve order by comparing full impact on all tanks
4. Never assume valve effects are limited to connected tanks

### Iterative Valve Adjustment
- Check valve effects on connected tanks before/after operation
- Use sequential valve activation to incrementally adjust levels
- Prioritize valves impacting most constrained tanks first

### High-Impact Valve Prioritization
- Identify tanks with extreme level disparities (HIGH/LOW)
- Focus on valves directly affecting critical target tanks
- Monitor key tanks (e.g., D) through repeated valve use

### Key Strategies
- **Evaluate Comparisons First**: Check A/B, B/C, and C/D levels before opening any valve. Valve effects depend on these relationships (HIGH/EQUAL/LOW).
- **Sequence by Dependency**: Prioritize tanks with tighter constraints (e.g., adjust B before D if B affects multiple valves).
- **Repeat Valves for Precision**: Apply the same valve multiple times for incremental changes, especially when direct adjustments are limited by comparison rules.
- **Indirect Effects**: Valves impact non-assigned tanks (e.g., V1 reduces B and increases D).
- **Incremental Adjustment**: Repeated valve openings can gradually adjust levels (e.g., V1 increases D by 1 per use).

### Final State Check
Always verify the final state matches the goal before exhausting the budget. Critical tanks (A-D) must align exactly with the target.


## Transition rules

## Transition Rule Evidence
See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed examples of how each valve's four-tank changes interact across all tanks.

## File references/transition-rule-evidence.md

---
title: Transition Rule Evidence
description: Detailed examples of valve effects and tank comparisons
---

## Valve Effect Examples
- **V1 (A-B)**: If A > B, decrease A by 1; if A < B, increase B by 1.
- **V2 (B-C)**: If B = C, decrease B by 1 and increase C by 1.
- **V3 (C-D)**: If C > D, transfer 1 from C to D; if C < D, transfer 1 from D to C.

## Indirect Impact Cases
- Opening V3 may indirectly raise D through cascading effects from V2.
- Sequential valve use (e.g., V3 → V2) can create synergies for multi-tank alignment.

## Key Evidence for Transition Rules
- In instance H04, opening V3 first when C=D increased A/B, demonstrating that valve order impacts non-connected tanks via cascading redistribution.
- Valves affect intermediate tanks (e.g., V3 impacts C/D, which influences B via V1), enabling indirect adjustments to unrelated tanks.
- Consistently comparing connected tanks (e.g., A vs B) allows predictable adjustments: reduce higher tanks, increase lower ones, ensuring steady progress toward the goal state.

