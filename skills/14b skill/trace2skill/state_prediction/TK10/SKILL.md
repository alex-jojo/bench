# Complete skill directory

## File SKILL.md

---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Tank Assignments
- V1 affects tanks A and B
- V2 affects tanks B and C
- V3 affects tanks C and D

### Comparison-Adjustment Logic
| Comparison | Left Tank | Right Tank |
|------------|-----------|------------|
| HIGH       | -1        | +1         |
| EQUAL      | 0         | 0          |
| LOW        | +1        | -1         |

### Zero-Level Enforcement
After applying changes, explicitly set any negative tank levels to zero.

**Critical Constraint**: Changes must only occur in tanks connected to the opened valve. Ignore all other tanks during calculations.

### EQUAL Comparison Handling
When comparison results are EQUAL:
- No level changes are allowed
- The valve must leave both tanks unchanged
- This applies to all valves (V1/V2/V3)

### Conservation of Water Principle
All valve operations must maintain water balance between connected tanks:
- For V1: ΔA = -ΔB (e.g., A+1/B-1 or vice versa)
- For V2: ΔB = -ΔC
- For V3: ΔC = -ΔD

### Valve-Specific Tank Pairing Rules
Each valve affects only its assigned pair: V1 (A-B), V2 (B-C), V3 (C-D). Verify that changes only occur in these pairs during valve operations.

### Directional Adjustment Rules
Adjustments must follow comparison results:
- HIGH (left > right): decrease left, increase right
- LOW (left < right): increase left, decrease right
- EQUAL: no change

### Validation Checkpoints
1. Verify all changes occur only in the valve's assigned tanks
2. Confirm no tank is modified by more than ±1
3. Ensure unrelated tanks match the 'before' state exactly
4. After any valve operation, set negative tank levels to zero
5. Confirm paired adjustments (A/B, B/C, C/D) with opposite signs
6. After each action, verify:
   - All tank levels match the goal (A, B, C, D)
   - No tank exceeds the goal by more than 1 unit
   - D remains stable unless explicitly required to change

### Goal-Aligned Adjustments
Prioritize reducing excess in tanks that exceed the goal state. For example, if B = 10 exceeds the target of 9, use V2 to decrement B.

### Strategic Cumulative Planning
Evaluate each valve's impact against the final target state, not just immediate transitions. For example, if D must decrease overall, avoid steps that raise D even if locally valid.

### Minimize Unnecessary Adjustments
Once a tank reaches its target level, avoid modifying it further. Focus only on tanks that still require adjustment to prevent wasted steps and unintended changes.

### Reference Material
- See [references/valve-transition-rules.md](references/valve-transition-rules.md) for the full table of valve-specific changes based on tank comparisons.


## Valve-Specific Response Patterns

Each valve (V1, V2, V3) has fixed response patterns based on comparisons of its assigned tanks:
- V1 (A-B): Increases B when A=B, decreases B and increases D when A<B
- V2 (B-C): Reduces B when B>C, increases C when B<C
- V3 (C-D): Decreases D when C=D, increases C when C<D
Always analyze tank comparisons before acting to predict valve outcomes.

## Targeted Valve Selection

Prioritize valves that directly influence tanks needing correction:
- Use V3 to adjust D when D exceeds goal values
- Use V2 to balance B and C when B is HIGH relative to C
- Use V1 to stabilize A-B pairs when A and B are mismatched

## Inter-Tank Dependencies

Account for cascading effects through valve interactions:
- Opening V1 can indirectly affect D
- Changes in B via V2 may require subsequent V1/V3 adjustments
- Monitor all tanks after any action, even if only indirectly affected

## File references/valve-transition-rules.md

# Valve Transition Rules

This table defines the exact four-tank level adjustments for each valve (V1, V2, V3) based on the comparison state (HIGH/EQUAL/LOW) of its assigned tanks. Refer to this table when applying valve actions.

