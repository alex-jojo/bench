# One-Step State Transitions

## Action "V1"

- When A > B, level_delta=[-1,1,0,1] (evidence: TK05-004)
- When A == B, level_delta=[-1,0,0,0] (evidence: TK05-001)
- When A < B, level_delta=[-1,0,1,0] (evidence: TK05-003)

The effect is unknown when no single branch applies.

## Action "V2"

- When comparison_case EQUAL, level_delta (evidence: TK05-002)
- When comparison_case HIGH, level_delta (evidence: TK05-009)
- When comparison_case LOW, level_delta (evidence: TK05-010)

The effect is unknown when no single branch applies.

## Action "V3"

- When C > D, apply delta [0,-1,0,-1], then clamp to zero if negative (evidence: TK05-005, TK05-006)
- When C < D, apply delta [0,-1,1,1], then clamp to zero if negative (evidence: TK05-007)
- When C == D, apply delta [0,0,0,1], then clamp to zero if negative (evidence: TK05-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting deltas for V3 HIGH case between buckets TK05-005 (delta [0,-1,0,-1]) and TK05-006 (delta [0,-1,0,0]). Clamping explains some discrepancies but does not resolve the underlying inconsistency in observed level_deltas for D when C > D.
