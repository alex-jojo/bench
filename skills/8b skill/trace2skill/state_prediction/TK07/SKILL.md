# Complete skill directory

## File SKILL.md

---
name: tk07-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Assignments
- **V1** affects A and B
- **V2** affects B and C
- **V3** affects C and D

### Comparison Logic
Before opening a valve, compare connected tanks (e.g., V1 compares A and B). Use HIGH/EQUAL/LOW to determine effects:
- **V1 (A-B)**: If A > B (HIGH): A-1, B+1; if A < B (LOW): A+1, B-1; if EQUAL: no change
- **V2 (B-C)**: If B > C (HIGH): B-1, C+1; if B < C (LOW): B+1, C-1; if EQUAL: no change
- **V3 (C-D)**: If C > D (HIGH): C-1, D+1; if C < D (LOW): C+1, D-1; if EQUAL: no change

### Valve-Specific Effects
Valves only modify directly connected tanks:
- **V1**: Adjusts A and B based on their comparison
- **V2**: Adjusts B and C based on their comparison
- **V3**: Adjusts C and D based on their comparison

### Priority Rules
1. Prioritize valves directly connected to target tanks (V1 for A/B, V2 for B/C, V3 for C/D)
2. Address valves in sequence V1 → V2 → V3 for incremental control
3. Reapply the same valve up to 2 times if tanks remain imbalanced

### Validation Checklist
- Confirm all valve effects apply simultaneously
- Clamp levels ≥0 after operations
- Verify comparisons match pre-action states
- Track valve usage count to avoid over-application
- Monitor zero-level tanks to prevent unintended stabilization

### Critical Warnings
- **Never** modify tanks outside assigned pairs
- Always verify comparisons before applying changes
- Avoid assuming cumulative effects without verifying intermediate states

See [transition-rule-evidence.md](references/transition-rule-evidence.md) for detailed effect examples.


## File references/transition-rule-evidence.md

## Valve Effect Examples
1. **V2 opening when B > C**: Tank C decreases by 1
2. **V2 opening when B = C**: Both B and C change (e.g., B-1/C+1)
3. **V3 opening when C < D**: Tank C increases by 1

**Key**: Never alter non-assigned tanks. All changes happen simultaneously.

