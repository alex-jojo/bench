# One-Step State Transitions

## Action "K1"

- When AB not in before_state, add AC (evidence: R07-001)
- When AB in before_state, add CE (evidence: R07-004)
- When BD in before_state, remove BD (evidence: R07-008)

The effect is unknown when no single branch applies.

### Unresolved

- The interaction between AB's presence and BD's presence in the same state is not explicitly resolved. The rule assumes these conditions are independent, but the environment may have dependencies not captured in the provided transitions.

## Action "K2"

- When CD is present in before, remove CD (evidence: R07-009)
- When CD is not present in before, no change (evidence: R07-009)

The effect is unknown when no single branch applies.

## Action "K3"

- When BE not present in before state, add BE (evidence: R07-003)
- When BE present in before state, no change (evidence: R07-003)

The effect is unknown when no single branch applies.

### Unresolved

- R07-005 claims DE is added regardless of state, conflicting with inspection pair BE's relationship
- R07-006's skill contradicts its own transitions by claiming BE removal when it's not observed
