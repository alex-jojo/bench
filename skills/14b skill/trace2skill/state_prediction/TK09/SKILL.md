# Complete skill directory

## File SKILL.md

---
name: tk09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Delta Rules

Each valve applies distinct change vectors based on comparison cases between its assigned tanks:

- **V1 (A-B)**:
  - LOW (A < B): [0, -1, -1, 0] (e.g., H04-1: [4,8,2,6] → [4,7,1,6])
  - EQUAL (A = B): [0, 0, 0, 0]
  - HIGH (A > B): [0, +1, +1, 0] (from H05)

- **V2 (B-C)**:
  - HIGH (B > C): [0, +1, -1, 0] (e.g., H04-3: [3,7,1,7] → [3,8,0,7])
  - EQUAL (B = C): [0, 0, 0, 0]
  - LOW (B < C): [0, -1, +1, 0] (from H05)

- **V3 (C-D)**:
  - LOW (C < D): [0, 0, -1, +1] (e.g., H04-2: [4,7,1,6] → [4,7,0,7])
  - EQUAL (C = D): [0, 0, 0, 0]
  - HIGH (C > D): [0, 0, +1, -1] (from H04)

**Sequential Actions:** Multiple valve actions may be required to reach goals (e.g., three V1 actions followed by V2 in H05). Always apply changes simultaneously and clamp negative values to 0.

**Validation Checkpoints**:
- ❌ Do not modify tanks outside the valve's assignment (e.g., V3 affects only C/D)
- ❌ Ensure deltas for HIGH/LOW/EQUAL cases match the rules table
- ✅ Clamp all tank levels to ≥0 after applying deltas
- ✅ Verify delta application scope matches valve assignments

## Enforce Simultaneous Updates
Apply all four tank updates from a valve operation at once. Do not process changes sequentially. If a tank's level would drop below zero, set it to zero after applying all deltas simultaneously.

## Delta Consistency
Each valve has a fixed delta vector for each comparison case (HIGH, EQUAL, LOW). The same valve/action must produce identical deltas when applied to the same comparison case, regardless of other variables.

## Comparison Case Accuracy
Determine the comparison case by strictly comparing the assigned tanks for the valve:
- V1: Compare A vs B
- V2: Compare B vs C
- V3: Compare C vs D
Use HIGH, EQUAL, or LOW based on this comparison to select the correct delta vector.

## Procedural Steps for Valve Actions
1. **Identify the specified valve** (V1/V2/V3)
2. **Compare connected tanks** (A/B, B/C, or C/D) to determine comparison case (HIGH/EQUAL/LOW)
3. **Apply pre-defined delta vector** for that valve and comparison case
4. **Update all four tanks simultaneously**, clamping negative values to zero

**Failure Point**: Incorrect tank modifications occur when steps 1-2 are skipped or misapplied.

## Valve-Specific Tank Assignments
Each valve affects specific tank pairs:
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

**Critical Rule**: Only the tanks explicitly connected to the opened valve may be modified. Changes to other tanks violate the task constraints.

- [transition-rules](references/transition-rules.md)

- [valve-delta-rules](references/valve-delta-rules.md)

- [valve-tanks-and-deltas](references/valve-tanks-and-deltas.md)


## File references/transition-rules.md

---
name: transition-rules-examples
description: Examples of correct delta application and comparison case determination
---

## Valve-Specific Comparison Rules

### V1 (A-B comparison)
**LOW (A < B):** Delta = [0, -1, -1, 0]  
Example: Before = [5, 8], After = [5, 7, 0, 0] (C/D unchanged by V1 delta)

**EQUAL (A = B):** Delta = [0, 0, 0, 0]  
Example: Before = [4, 4], After = [4, 4, 0, 0]

**HIGH (A > B):** Delta = [0, +1, +1, 0]  
Example: Before = [7, 3], After = [7, 4, 0, 0]

### V2 (B-C comparison)
**HIGH (B > C):** Delta = [0, +1, -1, 0]  
Example: Before = [0, 8, 6, 0], After = [0, 9, 5, 0]

### V3 (C-D comparison)
**LOW (C < D):** Delta = [0, 0, -1, +1]  
Example: Before = [0, 0, 5, 8], After = [0, 0, 4, 9]

## File references/valve-delta-rules.md

# Valve Delta Rule Examples

This file contains detailed delta vectors for each valve and comparison case. For example:

- **V1 (A-B)**:
  - HIGH: [0, +1, +1, 0]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, -1, -1, 0]

- **V2 (B-C)**:
  - HIGH: [0, +1, -1, 0]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, -1, +1, 0]

- **V3 (C-D)**:
  - HIGH: [0, 0, +1, -1]
  - EQUAL: [0, 0, 0, 0]
  - LOW: [0, 0, -1, +1]

## File references/valve-tanks-and-deltas.md

---
name: valve-tanks-and-deltas
description: Valve-specific tank assignments and delta examples
---

## Valve-Tank Relationships
- **V1**: A and B
- **V2**: B and C
- **V3**: C and D

## Delta Application Rules
Deltas must only affect tanks explicitly connected to the valve. For example:
- V2 operations must never modify tank D.
- Delta vectors are determined by the comparison case (HIGH/EQUAL/LOW) of the assigned tanks.

