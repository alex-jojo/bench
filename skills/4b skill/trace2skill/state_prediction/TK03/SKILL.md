# Complete skill directory

## File SKILL.md

---
name: tk03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. Identify valve assignments: V1 (A-B), V2 (B-C), V3 (C-D)
2. Compare assigned tanks before activation (HIGH, EQUAL, LOW)
3. Apply valve effects only to assigned tanks; others remain unchanged
4. Use comparison result to determine delta (-1, 0, +1) for assigned tanks
5. After changes, set all tank levels to zero if negative

### Valve Effects
- **V1 (A-B):** If A > B (HIGH), A decreases by 1; if A < B (LOW), B decreases by 1; if EQUAL, no change.
- **V2 (B-C):** If B > C (HIGH), B decreases by 1; if B < C (LOW), C decreases by 1; if EQUAL, no change.
- **V3 (C-D):** If C > D (HIGH), C decreases by 1; if C < D (LOW), C increases by 1 and D decreases by 1; if EQUAL, C decreases by 1.

### Validation
- Ensure same comparison scenario produces identical tank-level changes
- Confirm no unintended modifications to non-assigned tanks
- Verify non-negative levels after all changes

### Budget Guidance
Prioritize high-impact steps that directly advance toward the goal. Check budget after each action to avoid exceeding limits.

### Sequential Valve Use
Repeating the same valve operation incrementally adjusts target tanks. Use this for precise level targeting.

### Valve Selection Strategy
Choose V1 for A/B, V2 for B/C, and V3 for C/D based on the tank pair that needs adjustment.

### Comparison Handling
- **EQUAL**: When tanks are equal, the left tank increases by 1 and the right decreases by 1.
- **HIGH**: When left > right, both tanks increase by 1.
- **LOW**: When left < right, the left increases by 1 and the right decreases by 1.

### Iterative Valve Use
Use the same valve repeatedly in successive steps to gradually align tank levels toward the goal.


## References

references/transition-rule-evidence.md: Detailed comparison-based valve effect rules

## File references

## Transition Rule Evidence

| Valve | Assigned Tanks | Comparison Rule | Effect Example |
|------|----------------|------------------|----------------|
| V1   | A-B            | HIGH             | A-1, B+0       |
| V2   | B-C            | EQUAL            | B-0, C+0       |
| V3   | C-D            | LOW              | C+1, D-1       |

*Effects apply to assigned tanks only. All changes happen simultaneously. Resulting levels cannot be negative.*

