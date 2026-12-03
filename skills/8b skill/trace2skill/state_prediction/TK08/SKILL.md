# Complete skill directory

## File SKILL.md

---
name: tk08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignment Scope
Valves modify only their assigned tank pairs:
- V1: A and B
- V2: B and C
- V3: C and D

### Pre-Valve Comparison Logic
1. Compare left vs right tanks (e.g., B vs C for V2)
2. Use HIGH/EQUAL/LOW to determine delta values
3. Apply changes only to assigned tanks

### Valve Effect Rules
- **V1 (A-B)**: HIGH (A>B) → A-1, B+1; LOW (A<B) → A+1, B-1; EQUAL → no change
- **V2 (B-C)**: HIGH (B>C) → B-1, C+1; LOW (B<C) → B+1, C-1; EQUAL → no change
- **V3 (C-D)**: HIGH (C>D) → C-1, D+1; LOW (C<D) → C+1, D-1; EQUAL → no change

### Budget Optimization
Prioritize valves directly impacting target tanks. For example:
- Use V2 to increase B when B < target
- Use V3 to adjust D only when C < D

### Overshoot Prevention
- Check if D == target before using V3
- Use V2 to adjust B/C when D is overfilled

### Validation Checklist
1. Confirm valve assignments match tank pairs
2. Verify comparison logic (HIGH/EQUAL/LOW)
3. Ensure all changes apply simultaneously and levels ≥ 0

See [Valve Effects](references/valve-effects.md) and [Adjustment Patterns](references/sequential-patterns.md) for detailed examples and sequential strategies.


## File references/sequential-patterns.md

---
# Sequential Adjustment Patterns

## Priority Rules
1. Address tanks with largest discrepancies first
2. Use valves affecting two tanks for balanced adjustments

## Gradual Correction
1. Identify highest absolute difference
2. Apply corresponding valve
3. Repeat until target state achieved
---

## File references/valve-effects.md

---
# Valve Effect Examples

## V1 (A-B)
- A > B → A-1, B+1
- A < B → A+1, B-1
- Equal → no change

## V2 (B-C)
- B > C → B-1, C+1
- B < C → B+1, C-1
- Equal → no change

## V3 (C-D)
- C > D → C-1, D+1
- C < D → C+1, D-1
- Equal → no change

## Edge Case Handling
- Resulting levels below zero are clamped to zero
- All changes apply simultaneously to connected tanks
---

