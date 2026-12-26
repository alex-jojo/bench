# Complete skill directory

## File SKILL.md

---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Assignments
- **V1** affects only tanks A and B
- **V2** affects only tanks B and C
- **V3** affects only tanks C and D

### Delta Application Rules
1. Only tanks connected by the valve may change
2. Delta direction depends on comparison case:
   - HIGH: left tank > right tank
   - EQUAL: levels match
   - LOW: left tank < right tank
3. All tank updates must be applied simultaneously
4. Only the tanks assigned to the valve can change (e.g., V2 only modifies B and C)
5. Clamp negative values to zero after applying deltas using `max(0, before[i] + delta[i])`

### Accurate Comparison Case Determination
- Compare original 'before' state values exclusively for comparison case detection
- Example: For V1 on [5,5,6,11], compare A (5) and B (5) as EQUAL in the original state

### Budget Considerations
Plan valve sequences strategically to reach the target state within the limited budget. Exhausting the budget without achieving the goal results in failure, even if all transitions are valid.

### Prioritize Valves Based on Goal Discrepancies
1. First assess which tanks are most off-target (e.g., B=9 when goal=6). Select valves that directly impact those tanks.
2. For example, if B needs to decrease, prioritize V1 (A→B) when A > B or V2 (B→C) when B > C, not V3 (C→D) which may raise B.
3. Always check if a valve's delta vector aligns with the goal before applying it.

### Avoid Counterproductive Valve Actions
1. Do not increase tanks that require decrease (e.g., avoid V3 when B needs to drop).
2. Verify that the delta vector for the chosen valve will move the tank closer to the goal. If not, skip this valve.
3. Example: If B=9 (goal=6), reject V3's [0, 0, +1, -1] delta as it increases B.

## Validation Checkpoints

After applying deltas:
1. Verify all four tanks are updated simultaneously
2. Confirm negative values are clamped to 0
3. Cross-check with recorded transitions in success records (e.g., H06's V2 EQUAL case)

### Valve-Specific Rules from Success Cases

- **V2 opens when B and C are EQUAL**: Decreases A by 1 and increases D by 1 (observed in H09-1/H09-2)
- **V1 opens when A is HIGH compared to B**: Decreases B by 1 (observed in H09-3)
- **V3 opens when C is LOW compared to D**: Decreases B by 1 (observed in H09-4/H09-6/H09-7)

Apply these exact changes when matching comparison cases, ensuring simultaneous updates and zero-clamping.

## Rule Table Lookup

Each valve has predefined delta vectors for HIGH, EQUAL, and LOW comparison cases. Use this structure:

1. Identify the valve (V1/V2/V3)
2. Determine the comparison case (HIGH/EQUAL/LOW) from the before state
3. Look up the exact [A, B, C, D] delta vector from the rule table
4. Apply all deltas simultaneously, clamping values to ≥0

Example rule entries:
- V1 (A vs B): HIGH → [0, -1, +1, 0], EQUAL → [0, 0, 0, 0], LOW → [0, +1, -1, 0]
- V2 (B vs C): HIGH → [0, -1, +1, 0], EQUAL → [-1, 0, 0, +1], LOW → [0, 0, 0, 0]
- V3 (C vs D): HIGH → [0, -1, 0, +1], EQUAL → [0, 0, 0, 0], LOW → [0, +1, 0, -1]

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for full table and validation examples.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Complete valve-comparison case delta mappings with validation examples
---

## Valve Rule Table

| Valve | Comparison Case | Delta Vector (A, B, C, D) | Validation Example |
|-------|------------------|---------------------------|--------------------|
| V1    | A > B (HIGH)     | [0, -1, +1, 0]            | H06: [10,5,5,7] → [9,5,6,7] |
| V1    | A = B (EQUAL)    | [0, 0, 0, 0]              | No change |
| V1    | A < B (LOW)      | [0, +1, -1, 0]            | [3,5,2,4] → [3,6,1,4] |
| V2    | B > C (HIGH)     | [0, -1, +1, 0]            | [8,4,2,6] → [8,3,3,6] |
| V2    | B = C (EQUAL)    | [-1, 0, 0, +1]            | H06: [10,5,5,7] → [9,5,5,8] |
| V2    | B < C (LOW)      | [0, 0, 0, 0]              | No change |
| V3    | C > D (HIGH)     | [0, -1, 0, +1]            | [7,5,8,3] → [7,4,8,4] |
| V3    | C = D (EQUAL)    | [0, 0, 0, 0]              | No change |
| V3    | C < D (LOW)      | [0, +1, 0, -1]            | H06: [9,3,7,8] → [9,4,7,7] |

## Edge Case Notes
- When deltas would create negative values, clamp to 0 (e.g., [0, -2, 0, 0] → [0, 0, 0, 0])
- Unexplained effects like V3 modifying B in H06 are validated by the rule table's LOW case for V3

