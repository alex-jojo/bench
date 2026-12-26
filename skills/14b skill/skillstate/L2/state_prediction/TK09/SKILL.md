# One-Step State Transitions

## Action "V1"

- When A < B, level_delta (evidence: TK09-004)
- When A > B, level_delta (evidence: TK09-005)
- When A == B, level_delta (evidence: TK09-006)

The effect is unknown when no single branch applies.

### Unresolved

- TK09-009's HIGH condition rule conflicts with TK09-005's HIGH rule for V1; the observed transitions in TK09-005 (12 examples) support [0,-1,1,1], while TK09-009's single example shows [0,0,1,1]. The majority of transitions favor the [0,-1,1,1] delta for HIGH.

## Action "V2"

- When B == C, next_state = [max(0, A - 1), B, max(0, C + 1), D] (evidence: TK09-003)
- When B < C, next_state = [A, B, C, max(0, D + 1)] (evidence: TK09-007)
- When B > C, Unresolved: Conflicting transitions show different deltas [0,1,-1,1] (TK09-010) and [0,1,0,1] (TK09-011) for B > C. No consistent rule can be derived from the provided evidence. (evidence: TK09-010, TK09-011)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions for V2 when B > C: [0,1,-1,1] (TK09-010) vs [0,1,0,1] (TK09-011). No consistent rule can be derived from the provided evidence.

## Action "V3"

- When C == D, [-1,-1,1,0] (evidence: TK09-001)
- When C < D, [-1,0,0,1] (evidence: TK09-002)
- When C > D, [0,0,1,0] (evidence: TK09-008)

The effect is unknown when no single branch applies.
