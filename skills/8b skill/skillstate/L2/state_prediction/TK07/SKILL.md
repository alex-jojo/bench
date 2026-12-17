# One-Step State Transitions

## Action "V1"

- When A > B, level_delta (evidence: TK07-005, TK07-007, TK07-012)
- When A == B, level_delta (evidence: TK07-012)
- When A < B, level_delta (evidence: TK07-003)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for HIGH comparison case (A > B) shows inconsistent delta patterns when B=0 (e.g., [0,0,1,0] vs [0,-1,1,0]). The clamping behavior may affect the observed delta, but the training data lacks explicit examples for B=0 in HIGH cases.

## Action "V2"

- When B > C, level_delta (evidence: TK07-006)
- When B == C, level_delta (evidence: TK07-001)
- When B < C, level_delta (evidence: TK07-002)

The effect is unknown when no single branch applies.

### Unresolved

- TK07-008

## Action "V3"

- When C < D, level_delta (evidence: TK07-004)
- When C == D, level_delta (evidence: TK07-009)
- When C > D, level_delta (evidence: TK07-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting delta for C > D case between bucket TK07-010 (delta [1,-1,1,0]) and TK07-011 (delta [1,0,1,0]). Resolved by noting clamping results in observed delta [1,0,1,0] but underlying delta is [1,-1,1,0].
