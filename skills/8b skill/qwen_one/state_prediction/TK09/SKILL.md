

```markdown
# Water Level Valve Skill

## Supported Rules
For each valve, the level changes depend on the comparison between its connected tanks:

### V1 (A and B)
- **HIGH (A > B)**: B increases by 1
- **EQUAL (A == B)**: B increases by 1
- **LOW (A < B)**: A increases by 1

### V2 (B and C)
- **HIGH (B > C)**: C increases by 1
- **EQUAL (B == C)**: C increases by 1
- **LOW (B < C)**: B increases by 1

### V3 (C and D)
- **HIGH (C > D)**: C increases by 1
- **EQUAL (C == D)**: C increases by 1
- **LOW (C < D)**: D increases by 1

## Applicability
These rules apply when opening a single valve (V1, V2, or V3) exactly once, with the other valves inactive. Changes are applied simultaneously to the connected tanks, with levels clamped to zero if negative.

## Unresolved Cases
- **V1 EQUAL**: In H05, opening V1 when A == B (e.g., [8,8,8,4]) resulted in B decreasing, conflicting with the rule. This may indicate a special case or data inconsistency.
- **V2 LOW**: In H07, opening V2 when B < C (e.g., [3,3,7,6]) resulted in no change, conflicting with the rule.
- **V3 HIGH**: In H14, opening V3 when C > D (e.g., [3,8,6,2]) resulted in C increasing, aligning with the rule.

## Trajectory Examples
- **H01**: V2 (EQUAL) → C increases by 1
- **H02**: V3 (EQUAL) → C increases by 1
- **H14**: V3 (HIGH) → C increases by 1
- **H05**: V1 (HIGH) → B increases by 1
```