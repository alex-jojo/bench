# One-Step State Transitions

## Action "V1"

- When A < B, delta [0,-1,0,1] (B decreases by 1, D increases by 1, A and C unchanged) (evidence: TK10-001)
- When A == B, delta [0,1,0,0] (B increases by 1, others unchanged) (evidence: TK10-006)
- When A > B, delta [1,0,-1,1] (A increases by 1, C decreases by 1 (clamped to 0), D increases by 1, B unchanged) (evidence: TK10-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in TK10-009 for A > B case (delta [1,0,0,1]) are overridden by consistent transitions in TK10-008 showing C decreases by 1 when A > B

## Action "V2"

- When B > C, level_delta [1,-1,0,-1] (evidence: TK10-007)
- When B == C, level_delta [0,-1,0,1] (evidence: TK10-002)
- When B < C, level_delta [0,0,0,1] (evidence: TK10-004)

The effect is unknown when no single branch applies.

## Action "V3"

- When before[2] < before[3], level_delta([0,0,0,-1]) (evidence: TK10-003)
- When before[2] > before[3], level_delta([0,1,-1,0]) (evidence: TK10-005)
- When before[2] == before[3], level_delta([1,1,0,-1]) (evidence: TK10-010)

The effect is unknown when no single branch applies.
