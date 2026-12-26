---
name: tk12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
- **V1** affects only tanks A and B
- **V2** affects only tanks B and C
- **V3** affects only tanks C and D

### Comparison Adjustment Rules
For the affected tank pair:
- **HIGH** (left > right): Decrease left by 1, increase right by 1
- **EQUAL**: Decrease one tank by 1, increase the other by 1 (symmetric adjustment)
- **LOW** (left < right): Increase left by 1, decrease right by 1

### Mandatory Validation Checks
1. Only the valve's assigned tanks may change
2. EQUAL comparisons must produce symmetric adjustments
3. Every valve action must alter at least one tank's level (no zero-net-change actions)

### Goal State Verification After Each Step
After every action, compare the current state to the goal. If diverging, adjust strategies immediately. For example, if tank levels are moving away from the target, re-evaluate valve choices in subsequent steps.

### Valve-Specific Adjustment Patterns
- **V1 (A-B):**
  - HIGH: A-1, B+1
  - EQUAL: A-1, B+1 (symmetric adjustment)
  - LOW: A+1, B-1
- **V2 (B-C):**
  - HIGH: B-1, C+1
  - EQUAL: B-1, C+1 (symmetric adjustment)
  - LOW: B+1, C-1
- **V3 (C-D):**
  - HIGH: C-1, D+1
  - EQUAL: C-1, D+1 (symmetric adjustment)
  - LOW: C+1, D-1

### Iterative Adjustment Strategy
Use sequential valve operations to gradually approach target states. Re-evaluate comparison states before each action to ensure progress. Repeated actions (e.g., alternating V2, V1, V3) allow incremental refinement.

### Global State Monitoring
Track changes in all four tanks (A-D), not just those directly connected to the valve. Valve operations can indirectly alter non-target tanks through system-wide pressure equalization.

### Prioritize Goal-Aligned Valves
Select valves that directly address the most critical discrepancies. For example, use V3 first to adjust C and D when those tanks have the largest gaps from the target.

### Compensate for Side Effects
Plan sequential adjustments to counteract unintended effects. For example, if V2 reduces B but later steps require higher B, schedule V3 to compensate in subsequent actions.

## Evaluation Checklist
1. **Compare Assigned Tanks**: Before opening a valve, explicitly determine the comparison state (HIGH, EQUAL, LOW) of its assigned tanks. For example, V1 requires comparing A vs. B.
2. **Apply Valve-Specific Changes**: Use pre-defined change patterns for each valve based on the comparison state. Document these patterns in references/transition-rules.md.
3. **Monitor All Tanks**: After applying changes, verify all four tanks (A-D) for unintended effects, as valves often impact non-assigned tanks.
