

```markdown
# Water Valve Skill for Tank Level Prediction

## Supported Rules
Each valve modifies two tanks based on their comparison (HIGH, EQUAL, LOW) before opening. Changes are applied simultaneously to all affected tanks, with levels clamped to zero if negative.

### Valve V1 (A and B)
- **HIGH (A > B)**: A decreases by 1, B increases by 1.
- **EQUAL (A = B)**: A decreases by 1, B increases by 1.
- **LOW (A < B)**: A increases by 1, B decreases by 1.

### Valve V2 (B and C)
- **HIGH (B > C)**: B decreases by 1, C increases by 1.
- **EQUAL (B = C)**: B decreases by 1, C increases by 1.
- **LOW (B < C)**: B increases by 1, C decreases by 1.

### Valve V3 (C and D)
- **HIGH (C > D)**: C decreases by 1, D increases by 1.
- **EQUAL (C = D)**: C decreases by 1, D increases by 1.
- **LOW (C < D)**: C increases by 1, D decreases by 1.

## Applicability
These rules apply to all trajectories where the specified valve is opened once, with the other valves inactive. The comparison is determined by the tanks assigned to the valve (left vs. right). 

## Unresolved Cases
- **Equal Case Ambiguity**: For V3, some trajectories (e.g., H09) show C increasing and D decreasing when C = D, contradicting the rule. This may indicate an exception or data inconsistency, but the majority of examples support the stated rules.
```