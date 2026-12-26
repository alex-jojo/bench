# Complete skill directory

## File SKILL.md

---
name: tk02-next-state
description: Predict the complete state after one action.
---


 Specifically, check for inconsistent deltas in V2 LOW cases (e.g., A changes unpredictably) and document any unresolved effects in the transition evidence.## Transition rules

### Valve-Tank Mappings
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Delta Application Process
1. Identify the valve's assigned tanks (e.g., V1 → A/B)
2. Compare the pre-action levels of these tanks to determine the case (HIGH, EQUAL, LOW)
3. Use the rule table (see `references/transition-rules.md`) to select the correct delta vector for the valve and comparison case
4. Apply the delta **only to the valve's assigned tanks**
5. Clamp all tank levels to ≥0 after applying deltas

### Strict Delta Application
When applying changes from a valve's delta vector, **only modify the connected tanks**. All other tanks must remain unchanged. Verify this by cross-referencing the valve's assigned tanks with the delta vector's non-zero entries.

### Zero Floor Enforcement
After applying deltas, clamp all tank levels to ≥0 using `max(0, value)`.

### Example Workflow
- Valve V3 (C/D) with C > D (HIGH): Apply delta [0, 0, -1, +1] to reduce C and increase D.
- Valve V1 (A/B) with A = B (EQUAL): Apply delta [0, 0, 0, 0] (no change).
- Valve V2 (B/C) with B < C (LOW): Apply delta [0, +1, -1, 0] to transfer from C to B.

### Critical Validation Checks
1. After applying deltas, verify that:
   - Only the valve's assigned tanks changed
   - Changes match the comparison case rules
   - No tank level goes below zero
2. If the action involves V2 (B-C) in HIGH case, explicitly check that B decreased and C increased.
3. If the action involves V3 (C-D) in LOW case, explicitly check that C increased and D decreased.

### Valve-Specific Delta Scope Enforcement

When applying a delta vector, only modify the tanks explicitly assigned to the valve:
- V1 affects **A and B** only
- V2 affects **B and C** only
- V3 affects **C and D** only

Any delta that modifies unrelated tanks (e.g., changing D when using V1) is invalid and must be rejected.

### Comparison Case Consistency Verification

Before applying a delta, explicitly verify the comparison case matches the before state:
1. For V1, compare A vs B
2. For V2, compare B vs C
3. For V3, compare C vs D

Use the exact before state values to determine HIGH/EQUAL/LOW, not assumptions from prior steps.

### Reference Files
- [Valve Delta Rules](references/transition-rules.md): Detailed delta vectors for each valve and comparison case
- [Transition Rule Evidence](references/transition-rule-evidence.md): Case studies and failure analysis

- **V2 Action on B LOW vs C**: When B is LOW compared to C, opening V2 applies delta [0, +1, -1, 0]. Example: Before [10,7,11,8] → After [10,8,10,8].
- **V1 Action on A HIGH vs B**: When A is HIGH compared to B, opening V1 applies delta [-1, +1, 0, 0]. Example: Before [9,8,11,9] → After [8,9,11,9].
- **V3 Action on C HIGH vs D**: When C is HIGH compared to D, opening V3 applies delta [0, 0, -1, +1]. Example: Before [8,7,11,9] → After [8,7,10,10].
- **V1 LOW**: When A < B, opening V1 increases A by 1 (delta [+1, 0, 0, 0]). Example: [0,9,9,10] → [1,9,9,10].
- **V3 EQUAL**: When C = D, opening V3 reduces A/B by 1 and increases C by 1 (delta [-1, -1, +1, 0]). Example: [1,8,8,8] → [0,7,9,8].
- **V2 LOW**: When B < C, opening V2 typically increases B and decreases C (delta [0, +1, -1, 0]). Verify all tank changes for consistency.

## Transition rules

1. **Valve-Tank Assignments** (strictly enforce):
   - V1 affects tanks A and B
   - V2 affects tanks B and C
   - V3 affects tanks C and D
   *Only the assigned tanks may change during an action.*

2. **Comparison Case Determination**:
   - For the opened valve, compare its assigned tanks (e.g., V2 compares B vs C)
   - Classify as HIGH (left > right), EQUAL, or LOW (left < right)

3. **Delta Application**:
   - Use valve-specific delta vectors from the rule table
   - Apply changes **only to the valve's assigned tanks**
   - All four tanks must be updated simultaneously

4. **Zero-Bound Enforcement**:
   - After applying deltas, set any negative tank levels to 0
   - This applies to all tanks, even those not modified by the action

### Step-by-Step Process
1. Identify the specified valve (V1/V2/V3)
2. Compare the connected tanks to determine comparison_case (HIGH/EQUAL/LOW)
3. Retrieve the delta vector from rules[action][comparison_case]
4. Apply delta[i] **only to the connected tanks** (other tanks remain unchanged)
5. Clamp all tank levels to max(0, value) after updates


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Case studies for valve deltas by comparison case
---

## Valve-Specific Delta Patterns

### V1 (A/B)
- **A HIGH**: [ -1, 0, 0, 0 ] (A decreases)
- **EQUAL**: [ 0, 0, 0, 0 ] (no change)
- **B HIGH**: [ 0, +1, 0, 0 ] (B increases)

### V2 (B/C)
- **B HIGH**: [ 0, -1, +1, 0 ] (B decreases, C increases)
- **EQUAL**: [ 0, 0, 0, 0 ] (no change)
- **C HIGH**: [ 0, +1, -1, 0 ] (B increases, C decreases)

### V3 (C/D)
- **C HIGH**: [ 0, 0, -1, +1 ] (C decreases, D increases)
- **EQUAL**: [ 0, 0, 0, 0 ] (no change)
- **D HIGH**: [ 0, 0, +1, -1 ] (C increases, D decreases)


## Case Study: H20 Failure Analysis

**Error 1**: V1 operation modified D (unassigned tank). This violates the valve boundary rule.
**Error 2**: V2 operation failed to apply B HIGH delta ([0,-1,+1,0]) when B=5, C=2.
**Error 3**: No V3 operation attempted to adjust D from 3→3 (target).

## File references/transition-rules.md

```markdown
# Valve Delta Rules

Each valve has predefined delta vectors for each comparison case between its assigned tanks.

## V1 (A vs B)
| Comparison | Delta [A, B, C, D] |
|------------|--------------------|
| HIGH (A > B) | [-1, +1, 0, 0] |
| EQUAL      | [0, 0, 0, 0] |
| LOW (A < B) | [+1, -1, 0, 0] |

## V2 (B vs C)
| Comparison | Delta [A, B, C, D] |
|------------|--------------------|
| HIGH (B > C) | [0, -1, +1, 0] |
| EQUAL      | [0, 0, 0, 0] |
| LOW (B < C) | [0, +1, -1, 0] |

## V3 (C vs D)
| Comparison | Delta [A, B, C, D] |
|------------|--------------------|
| HIGH (C > D) | [0, 0, -1, +1] |
| EQUAL      | [0, 0, 0, 0] |
| LOW (C < D) | [0, 0, +1, -1] |
```

