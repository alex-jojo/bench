# Complete skill directory

## File SKILL.md

---
name: tk02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Tank Associations
- **V1** affects tanks A and B
- **V2** affects tanks B and C
- **V3** affects tanks C and D

### Comparison State Rules
Each valve action follows fixed patterns based on pre-action comparisons between connected tanks:
- **HIGH (left > right):** Left tank decreases by 1, right tank increases by 1
- **EQUAL (left = right):** No changes occur
- **LOW (left < right):** Left tank increases by 1, right tank decreases by 1

### Isolation Rule
Only modify tanks directly connected to the opened valve. Unconnected tanks must remain unchanged.

### Zero-Level Constraints
If a modification would cause a tank level to drop below zero, set it to zero instead.

### Validation Checkpoints
1. After determining comparison state, cross-reference the valve's allowed change pattern
2. Ensure no changes occur to unconnected tanks (e.g., V1 affects only A/B)
3. Clamp negative values to 0 after applying changes

### Valve-Specific Behavior Rules

Each valve affects only its assigned tanks:
- **V1 (A/B):** Compare A vs B. When HIGH (A > B), transfer from A to B (-1 A, +1 B). When LOW (A < B), transfer from B to A (+1 A, -1 B). EQUAL: no change.
- **V2 (B/C):** Compare B vs C. When HIGH (B > C), transfer from B to C. When LOW (B < C), transfer from C to B. EQUAL: no change.
- **V3 (C/D):** Compare C vs D. When HIGH (C > D), transfer from C to D. When LOW (C < D), transfer from D to C. EQUAL: no change.

### Zero Boundary Enforcement
After any change, set negative tank levels to 0. Only the valve's assigned tanks may change; all others remain unchanged.

### Goal State Verification
After applying each action, immediately check if the resulting state matches the goal. If so, terminate the process to conserve budget.

### Consistent Rule Application
Valve behavior must be uniform for identical comparison states (HIGH/EQUAL/LOW). For example, when B > C (HIGH), V2 must apply the same adjustment every time.

### Comprehensive Valve Evaluation
Always consider all three valves when planning actions. If a goal requires modifying tanks outside the currently opened valve's scope, select the appropriate valve that directly affects those tanks.

### Validation Checkpoints
After applying a valve, verify: (1) connected tanks follow the expected adjustment pattern, and (2) non-connected tanks match observed side effects. Discrepancies indicate unresolved transitions that require further analysis.

Refer to [references/valve-rules.md](references/valve-rules.md) for detailed adjustment tables and [references/transition-rules.md](references/transition-rules.md) for structured valve-specific change patterns.


## Key Strategies

### Prioritize Target-Linked Valves
Focus on valves connected to tanks needing adjustment. For example, use V3 to modify C/D when C is a target.

### Evaluate Comparisons First
Check tank comparisons (HIGH/EQUAL/LOW) before applying a valve to predict its effect.

### Leverage Repeated Favorable Actions
Apply the same valve multiple times when comparisons are favorable (e.g., C > D with V3) to achieve incremental changes.

### Prioritize Critical Tanks
Address tanks with the largest discrepancies from the target first. This reduces complexity and avoids compounding errors in later transitions.

## File references/transition-rules.md

---
name: transition-rules
description: Valve-specific change patterns based on comparison states
---

## Valve Action Patterns

### V1 (A-B)
| Comparison | A Change | B Change |
|------------|----------|----------|
| HIGH (A>B) | -1       | +1       |
| EQUAL      | 0        | 0        |
| LOW (A<B)  | +1       | -1       |

### V2 (B-C)
| Comparison | B Change | C Change |
|------------|----------|----------|
| HIGH (B>C) | -1       | +1       |
| EQUAL      | 0        | 0        |
| LOW (B<C)  | +1       | -1       |

### V3 (C-D)
| Comparison | C Change | D Change |
|------------|----------|----------|
| HIGH (C>D) | -1       | +1       |
| EQUAL      | 0        | 0        |
| LOW (C<D)  | +1       | -1       |

## Validation Checkpoints
1. After determining comparison state, cross-reference the valve's allowed change pattern
2. Ensure no changes occur to unconnected tanks (e.g., V1 affects only A/B)
3. Clamp negative values to 0 after applying changes

## File references/valve-rules.md

---
name: valve-rules
description: Valve-specific adjustment rules for each comparison state
---

## Valve-Specific Transition Rules

Each valve has predefined adjustments based on the comparison between its associated tanks. These rules must be applied consistently:

### Valve V1 (A vs B)
| Comparison | A Change | B Change |
|-----------|----------|----------|
| A > B (HIGH) | A -1 | B +1 |
| A = B (EQUAL) | No change | No change |
| A < B (LOW) | A +1 | B -1 |

### Valve V2 (B vs C)
| Comparison | B Change | C Change |
|-----------|----------|----------|
| B > C (HIGH) | B -1 | C +1 |
| B = C (EQUAL) | No change | No change |
| B < C (LOW) | B +1 | C -1 |

### Valve V3 (C vs D)
| Comparison | C Change | D Change |
|-----------|----------|----------|
| C > D (HIGH) | C -1 | D +1 |
| C = D (EQUAL) | No change | No change |
| C < D (LOW) | C +1 | D -1 |

**Note:** All changes happen simultaneously. If a tank level would drop below zero, set it to zero.

