

```markdown
# Water Tank Valve Skill

## Supported Rules
Each valve (V1, V2, V3) modifies its connected tanks based on their comparison:

### V1 (A and B):
- **LOW (A < B)**: B decreases by 1.
- **HIGH (A > B)**: B increases by 1.
- **EQUAL (A == B)**: A increases by 1, B decreases by 1.

### V2 (B and C):
- **LOW (B < C)**: C decreases by 1.
- **HIGH (B > C)**: B increases by 1, C decreases by 1.
- **EQUAL (B == C)**: B decreases by 1.

### V3 (C and D):
- **LOW (C < D)**: D decreases by 1.
- **HIGH (C > D)**: C increases by 1, D decreases by 1.
- **EQUAL (C == D)**: C decreases by 1.

## Applicability
These rules apply to all trajectories where the specified valve is opened exactly once. Changes are applied simultaneously to the connected tanks, with tank levels clamped to zero if negative.

## Unresolved Cases
- **Trajectory H03** shows an unexpected change in tank A when V3 is opened, suggesting possible data inconsistencies. The rule for V3 assumes only C and D are modified.
- **Trajectory H11** and **H12** have failed episodes but contain valid individual steps, indicating partial rule adherence.

## Example Application
For **V1** with before levels [3,4,4,5]:
- A=3, B=4 → **LOW** → B decreases by 1 → after [3,3,4,6].
```