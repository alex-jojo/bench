# Complete skill directory

## File SKILL.md

---
name: tk01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

3. **Apply delta vector** from [transition-rule-evidence.md](references/transition-rule-evidence.md) for the valve and comparison_case. Apply the same delta to all four tanks [A, B, C, D] simultaneously### Step-by-Step Procedure
1. **Identify the valve** (V1: A/B, V2: B/C, V3: C/D) and compare connected tanks: HIGH (left > right), EQUAL (match), LOW (left < right)
2. **Determine comparison_case** using the valve's assigned tanks (e.g., V3 compares C and D)
3. **Apply delta vector** from [transition-rule-evidence.md](#transition-rule-evidence) for the valve and comparison_case. Apply the same delta to all four tanks [A, B, C, D] simultaneously
4. **Clamp values**: Use `max(0, before[i] + delta[i])` to prevent negatives
5. **Prioritize tank pairs**: Focus adjustments on valve-connected tanks; note indirect cross-tank effects (e.g., V2's HIGH case may affect D)

### Valve Connections
- V1 affects tanks A and B
- V2 affects tanks B and C
- V3 affects tanks C and D

### Comparison Directionality
Valves always compare the first tank in their pair to the second:
- V1: A (left) vs B (right)
- V2: B (left) vs C (right)
- V3: C (left) vs D (right)

### Delta Application Rules
- **HIGH (left > right)**: Decrease left, increase right
- **EQUAL**: Apply same delta to both tanks
- **LOW (left < right)**: Increase left, decrease right

### Adjustability Check
Always verify if a tank can be adjusted by the valve: D cannot be decreased via V3. If target requires D↓, avoid V3 and prioritize other valves.

### Strategic Patterns
- **EQUAL/LOW**: For EQUAL, raise right tank (e.g., V3 raises D when C=D); for LOW, balance pair (e.g., V1 adjusts A-B)
- **Stable Reapplication**: Reuse same valve in same case for consistent adjustments
- **Sequential Valve Use**: Cycle V3 → V2 → V1 → repeat for balanced progress
- **Success Validation**: Verify deltas match recorded patterns and handle edge cases explicitly

### Critical Delta Rule
When a valve opens, its delta vector applies to **all four tanks simultaneously**, not just its assigned pair. The comparison case between its assigned tanks (e.g., V1 compares A and B) determines the delta vector. Always verify all four tanks' changes, as unintended side effects across the entire state can occur.


## File references/transition-rule-evidence.md

## Valve Delta Rules

| Valve | EQUAL Case | LOW Case |
|-------|------------|----------|
| V1    | [0, 0, 0, 0] | [A-1, B+1, C+0, D+0] |
| V2    | [0, 0, 0, 0] | [A+0, B-1, C+1, D+0] |
| V3    | [0, 0, 0, 0] | [A+0, B+0, C-1, D+1] |

*Note: All changes apply simultaneously to all four tanks. Use these deltas for EQUAL/LOW comparisons only.*

