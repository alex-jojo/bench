# One-Step State Transitions

## Action "V1"

- When A < B, [0, -1, 0, 0] (B decreases by 1, others unchanged) (evidence: TK07-003)
- When A > B, [0, -1, 1, 0] (B decreases by 1, C increases by 1, others unchanged) (evidence: TK07-005)
- When A == B, [1, 1, 0, -1] (A and B increase by 1, D decreases by 1, C unchanged) (evidence: TK07-012)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for HIGH case: TK07-005 ([0,-1,1,0]) vs TK07-007 ([0,0,1,0]). Transitions in TK07-005 are consistent and more numerous, but TK07-007's single example suggests a different outcome. This discrepancy remains unresolved.

## Action "V2"

- When B == C, level_delta = [-1, 0, 0, 1] (evidence: TK07-001)
- When B > C, level_delta = [0, 0, -1, 0] (evidence: TK07-006)
- When B < C, level_delta = [-1, 1, -1, 0] (evidence: TK07-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for B < C: [-1, 1, -1, 0] vs [0, 1, -1, 0]. Data shows both deltas occur in transitions with B < C, making the rule indeterminate for this case.

## Action "V3"

- When C < D, level_delta [0,-1,0,0] (evidence: TK07-004)
- When C == D, level_delta [0,1,1,0] (evidence: TK07-009)
- When C > D, level_delta [1,-1,1,0] (evidence: TK07-010)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for HIGH case (C > D): TK07-010 reports [1,-1,1,0] while TK07-011 claims [1,0,1,0] but admits counterexamples where B decreases. Transitions in TK07-010 consistently show B decreases, so [1,-1,1,0] is prioritized per recorded results.
