# One-Step State Transitions

## Action "V1"

- When A > B, level_delta: [-1, 0, -1, 1] (evidence: TK02-003)
- When A == B, level_delta: [1, 0, 0, -1] (evidence: TK02-012)
- When A < B, level_delta: [1, 0, 0, 0] (evidence: TK02-013)

The effect is unknown when no single branch applies.

## Action "V2"

- When B > C, A-1, B, C, D (evidence: TK02-004)
- When B < C, A-1, B+1, C, D+1 (evidence: TK02-006)
- When B == C, A, B, C+1, D-1 (evidence: TK02-009)

The effect is unknown when no single branch applies.

## Action "V3"

- When comparison_case == 'EQUAL', delta = [-1, -1, 1, 0] (evidence: TK02-001)
- When comparison_case == 'LOW', delta = [-1, 0, -1, 0] (evidence: TK02-002)
- When comparison_case == 'HIGH', delta = [0, 0, 1, 0] (evidence: TK02-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting deltas for LOW case in buckets TK02-002, TK02-005, and TK02-007. However, all transitions for LOW case are consistent with delta [-1, 0, -1, 0].
