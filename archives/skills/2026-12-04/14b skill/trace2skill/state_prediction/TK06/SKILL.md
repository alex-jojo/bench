# Complete skill directory

## File SKILL.md

---
name: tk06-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve-Specific Tank Pairs
- **V1** affects tanks A (index 0) and B (index 1)
- **V2** affects tanks B (index 1) and C (index 2)
- **V3** affects tanks C (index 2) and D (index 3)

### EQUAL Comparison Inaction Principle
Valve actions must have no effect when the comparison is EQUAL. Changes are only allowed for HIGH or LOW comparisons.

### Comparison-Driven Effects
For each valve, compare the left and right tanks:
- **HIGH (left > right):** Decrease left by 1, increase right by 1
- **LOW (left < right):** Increase left by 1, decrease right by 1
- **EQUAL (left == right):** No change

### Dual-Tank Modification Requirement
All valve actions must simultaneously modify both assigned tanks. Single-tank changes are invalid.

### Zero-Clamping Enforcement
After applying changes, any negative levels must be clamped to zero. Verify all tank levels post-action.

### Valve-Specific Adjustment Patterns
- **V1 (A-B):** When A > B, increases A by +1, decreases C by -1, increases D by +1 (observed in success memory). When A < B, decreases A by 1.
- **V2 (B-C):** When B > C, increases C by 1, decreases D by 1. When B = C, increases A by +1.
- **V3 (C-D):** When C < D, increases B by 1, decreases D by 1. When C > D, decreases C by 1, increases D by 1.

### Non-Local Effects
Valve actions may affect tanks outside their assigned pair. After any valve action, always verify all four tanks (A, B, C, D) for changes, as effects can propagate across the system.

### Sequential Valve Strategy
Use V1 → V2 → V3 in sequence to enable systematic adjustments across all tanks. This ensures each tank is addressed incrementally.

### Verification Requirements
- Always verify that valve actions align with the current comparison state of connected tanks
- Track iterative changes across multiple valve applications
- Explicitly document when EQUAL states enable isolated tank modifications

### Proven Success Patterns
- **Indirect Adjustment Strategy**: Valves can influence non-connected tanks through side effects (e.g., V1 affecting D, V3 affecting B). Always check for these cascading effects.
- **EQUAL Comparison Utility**: Opening valves during EQUAL comparisons (e.g., A=B or B=C) can trigger unexpected but useful changes in other tanks. Test these scenarios explicitly.

### Transition Rule Details
See [references/transition-rules.md](references/transition-rules.md) for valve-specific comparison cases and clamping examples.


## File references/transition-rules.md

---
name: transition-rules
description: Valve-specific comparison cases and clamping examples
---

## Valve-Specific Comparison Logic

### V1 (A/B)
- **HIGH (A > B):** A decreases by 1, B increases by 1
- **LOW (A < B):** A increases by 1, B decreases by 1
- **EQUAL:** No change

### V2 (B/C)
- **HIGH (B > C):** B decreases by 1, C increases by 1
- **LOW (B < C):** B increases by 1, C decreases by 1
- **EQUAL:** No change

### V3 (C/D)
- **HIGH (C > D):** C decreases by 1, D increases by 1
- **LOW (C < D):** C increases by 1, D decreases by 1
- **EQUAL:** No change

## Zero-Clamping Examples
After any change:
- If A would be -2 → clamp to 0
- If B would be 5 → remains 5
- If C would be -1 → clamp to 0
- If D would be 3 → remains 3

