# Complete skill directory

## File SKILL.md

---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key Concepts
- **Valve Connections**: V1 (A/B), V2 (B/C), V3 (C/D). Always verify assignments before applying deltas.
- **Comparison Cases**: Determine HIGH/EQUAL/LOW between paired tanks (e.g., B vs C for V2) to select the correct delta vector.
- **Delta Vector Scope**: Apply full four-tank delta vector (A-D) simultaneously using next_state[i] = max(0, before[i] + delta[i]). Non-connected tanks inherit zero deltas.

### Valve Constraints
- Open **only the specified valve once**. Reusing valves causes unintended state changes.
- Delta vectors **affect all four tanks** but are designed to respect valve connections (e.g., V1 modifies A/B, V2 modifies B/C, V3 modifies C/D).

### Workflow Steps
1. Identify valve and its connected tanks.
2. Compare levels of connected tanks to determine the comparison case.
3. Apply the fixed delta vector for the valve and case to all four tanks simultaneously.
4. Clamp negative values to zero.
5. Track progress toward the goal to avoid budget exhaustion.

### Comparison Case Determination
1. For V1: Compare A and B
2. For V2: Compare B and C
3. For V3: Compare C and D

### Valve Delta Rules

| Valve | Comparison | A Δ | B Δ | C Δ | D Δ |
|-------|------------|-----|-----|-----|-----|
| V1    | HIGH       | +1  | +1  | 0   | 0   |
| V1    | EQUAL      | 0   | 0   | 0   | 0   |
| V1    | LOW        | -1  | -1  | 0   | 0   |
| V2    | HIGH       | 0   | +1  | +1  | 0   |
| V2    | EQUAL      | 0   | 0   | 0   | 0   |
| V2    | LOW        | 0   | -1  | -1  | 0   |
| V3    | HIGH       | 0   | 0   | +1  | +1  |
| V3    | EQUAL      | 0   | 0   | 0   | 0   |
| V3    | LOW        | 0   | 0   | -1  | -1  |

*Note: All changes apply simultaneously to all four tanks, with levels clamped to ≥0.*

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

## Valve Delta Rules

### V1 (A & B)
- HIGH (A>B): [1, 1, 0, 0]
- EQUAL (A=B): [0, 0, 0, 0]
- LOW (A<B): [-1, -1, 0, 0]

### V2 (B & C)
- HIGH (B>C): [0, 1, 1, 0]
- EQUAL (B=C): [0, 0, 0, 0]
- LOW (B<C): [0, -1, -1, 0]

### V3 (C & D)
- HIGH (C>D): [0, 0, 1, 1]
- EQUAL (C=D): [0, 0, 0, 0]
- LOW (C<D): [0, 0, -1, -1]

Apply full delta vector to all four tanks simultaneously. Set any tank below 0 to 0.

