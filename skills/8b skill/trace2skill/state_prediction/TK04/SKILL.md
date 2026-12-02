# Complete skill directory

## File SKILL.md

---
name: tk04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Comparison-Based Adjustments
Tank changes depend on relative levels between connected tanks:
- **HIGH**: left level > right level
- **EQUAL**: left level = right level
- **LOW**: left level < right level

**Critical Rule**: Only modify tanks explicitly connected to the opened valve. Changes to unassigned tanks indicate incorrect application.

### Valve Effect Rules
- **V1 (A-B)**: If A > B → A-1, B+1; if B > A → B-1, A+1; else no change.
- **V2 (B-C)**: If B > C → B-1, C+1; if C > B → C-1, B+1; else no change.
- **V3 (C-D)**: If C > D → C-1, D+1; if D > C → D-1, C+1; else no change.

### Pre-Operation Check Requirement
Before applying any valve effect, verify the relative levels of its connected tanks. Only modify directly connected tanks based on this comparison. Never alter tanks outside the valve's connection.

### Budget Prioritization
Evaluate which valve most directly reduces the difference between current and target levels before acting.

### Key Strategies
- **Valve Sequencing**: Prioritize valves based on tank disparities (e.g., V1→V2→V3 for A-B→B-C→C-D)
- **Iterative Adjustments**: Use repeated valve openings for controlled changes
- **Secondary Effects**: Monitor cascading influences across non-connected tanks

### Step-by-step Process
1. Compare connected tank pairs (A-B for V1, B-C for V2, C-D for V3) using HIGH/EQUAL/LOW.
2. Apply valve's fixed Δ levels based on comparison:
   - HIGH (left > right): left loses -1, right gains +1
   - EQUAL: no change
   - LOW (left < right): left gains +1, right loses -1
3. Sequential valve use isolates effects on distinct tank pairs.
4. Monitor intermediate states to avoid overshooting.

See [Valve Matrix](references/transition-rule-evidence.md), [Examples](references/transition-rules.md), [Redistribution](references/valve-redistribution.md), [Iterative Approach](references/iterative-approach.md), and [Secondary Effects](references/secondary-effects.md) for detailed analysis.


## File references/iterative-approach.md

## Iterative Valve Application
Use sequential valve openings to control changes. For example, adjusting V3 (C-D) first then V2 (B-C) allows precise manipulation of D via indirect pathways.

## File references/secondary-effects.md

## Secondary Tank Influence
Valves may affect non-connected tanks when their connected pair creates a comparison chain. For instance, V2 (B-C) can influence D if B/C levels trigger a cascade through other valves.

## File references/transition-rule-evidence.md

## Valve Effect Matrix
Each valve has fixed four-tank changes:

| Valve | A Change | B Change | C Change | D Change |
|-------|----------|----------|----------|----------|
| V1 (A-B) | +1/-1 | +1/-1 | -1/0 | -1/0 |
| V2 (B-C) | -1/0 | +1/-1 | +1/-1 | -1/0 |
| V3 (C-D) | -1/0 | -1/0 | +1/-1 | +1/-1 |

Changes depend on whether the connected tanks are HIGH, EQUAL, or LOW.

## File references/transition-rules.md

## Valve Behavior Examples
- **V3 when C < D**: C+1, D-1 (e.g., C=3, D=5 → C=4, D=4)
- **V2 when B = C**: No change (e.g., B=4, C=4 → remains 4/4)
- **V1 when A < B**: A+1, B-1 (e.g., A=2, B=5 → A=3, B=4)

Use these patterns to predict state changes systematically.

## File references/valve-redistribution.md

## Valve Redistribution Mechanics
Valves always equalize connected tanks by transferring 1 unit from higher to lower. If levels match, no change occurs. Example: V1 (A-B) with A=5, B=3 → A becomes 4, B becomes 4.

