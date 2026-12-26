# Complete skill directory

## File SKILL.md

---
name: tk10-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Tank Assignments
Each valve affects specific tank pairs:
- **V1**: Tanks A and B
- **V2**: Tanks B and C
- **V3**: Tanks C and D

**Strict Enforcement Rule**: Delta vectors must only modify tanks explicitly assigned to the valve. Changes to non-assigned tanks (e.g., modifying D when V1 is active) are invalid and must be avoided.

### Fixed Delta Vectors
Each valve-comparison pair (e.g., V1-LOW) has a fixed delta vector that must be applied identically every time. Retrieve deltas from the rule table using `delta = rules[action][comparison_case]`.

### Atomic Application
All tank updates from a valve action must be applied simultaneously. Partial updates or conditional application are invalid.

### Clamping Rule
After applying deltas, clamp any negative tank levels to zero using `max(0, before[i] + delta[i])`.

### Verification Checkpoints
1. Confirm the valve's connected tanks before applying changes
2. Validate the comparison case (HIGH/EQUAL/LOW) only for the connected tanks
3. Ensure no changes are applied to tanks outside the valve's connection
4. Apply all deltas simultaneously and clamp to zero

See [references/transition-rules.md](references/transition-rules.md) for exact delta vectors per valve/comparison case.

- **V1 Overuse Risk**: When A is near the target, avoid repeated V1 use. Each V1 activation increases A by +1 but decreases B by -1, risking overshoot.
- **V2 Limitation**: When B=C (EQUAL case), V2 only increases D by +1. For higher D goals, consider alternative strategies or earlier interventions.
- **V3 Caution**: Opening V3 when C is LOW compared to D reduces D by -1. Avoid V3 when D needs to increase.
- **Impact Evaluation**: Before applying a valve, verify the net effect on all tanks. For example, if A is at 6 and the goal is 7, consider whether V1 use might trigger an overshoot.

## Validation Checkpoints

After applying changes:
1. Verify only the valve's designated tanks were modified
2. Confirm no tank levels were unintentionally reduced below required goals
3. Ensure D tank changes only occur during V3 operations
4. Cross-check B tank levels after V2 operations to prevent systematic underflow


## File references/transition-rules.md

---
name: transition-rules
description: Valve-specific delta vectors for each comparison case
---

## Valve Delta Rules

Each valve (V1, V2, V3) has a fixed delta vector for each comparison case (HIGH, EQUAL, LOW). These deltas are applied to tanks [A, B, C, D] simultaneously.

### V1 (A-B)
- **HIGH (A > B):** [0, -1, 0, 0] (A unchanged, B decreases)
- **EQUAL (A = B):** [0, 0, 0, 0] (no change)
- **LOW (A < B):** [1, 0, 0, 0] (A increases, B unchanged)

### V2 (B-C)
- **HIGH (B > C):** [-1, 0, 1, 0] (B decreases, C increases)
- **EQUAL (B = C):** [0, 0, 0, 0] (no change)
- **LOW (B < C):** [0, 1, 0, 0] (B increases, C unchanged)

### V3 (C-D)
- **HIGH (C > D):** [0, 0, -1, 1] (C decreases, D increases)
- **EQUAL (C = D):** [0, 0, 0, 0] (no change)
- **LOW (C < D):** [0, 0, 1, 0] (C increases, D unchanged)

