# One-Step State Transitions

## Action "V1"

- When A < B, A:0, B:+1, C:0, D:-1 (evidence: TK03-008)
- When A == B, A:+1, B:-1, C:-1, D:0 (evidence: TK03-010)
- When A > B, A:+1, B:0, C:0, D:0 (evidence: TK03-011)

The effect is unknown when no single branch applies.

## Action "V2"

- When before[1] < before[2], next_state = [max(0, before[0]-1), max(0, before[1]-1), before[2]+1, before[3]] (evidence: TK03-001)
- When before[1] == before[2], next_state = [max(0, before[0]-1), before[1], max(0, before[2]-1), before[3]] (evidence: TK03-002)
- When before[1] > before[2], next_state = [before[0], before[1], before[2], before[3]+1] (evidence: TK03-007)

The effect is unknown when no single branch applies.

## Action "V3"

- When before[2] == before[3], level_delta [-1, 0, -1, 0] (evidence: TK03-003)
- When before[2] < before[3], level_delta [-1, 1, 1, 0] (evidence: TK03-005)
- When before[2] > before[3], level_delta [0, 0, -1, 0] (evidence: TK03-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting deltas for LOW case in bucket TK03-009 (delta [0,1,1,0]) vs. TK03-005 (delta [-1,1,1,0]). However, the transition in TK03-009 is consistent with applying the delta [-1,1,1,0] and clamping A to 0.
