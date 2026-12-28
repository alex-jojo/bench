# One-Step State Transitions

## Action "K1"

- When inspection_pair is AB and relationship is direct, add CD (evidence: R02-004)
- When inspection_pair is AB and relationship is indirect, add AB (evidence: R02-001)
- When inspection_pair is AB and relationship is disconnected, remove CE (evidence: R02-009)

The effect is unknown when no single branch applies.

## Action "K2"

- When inspection_pair is CD and CD is disconnected, add BC (evidence: R02-002)
- When inspection_pair is CD and CD is connected, remove CD (evidence: R02-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (R02-002 and R02-008) both apply to K2 but produce opposite effects based on CD's state. The training data shows BC is added when CD is disconnected and CD is removed when CD is connected, but the problem's instruction that 'the same button and relationship always select the same edit' conflicts with this. The correct rule must prioritize observed transitions, leading to a conditional rule based on CD's state.

## Action "K3"

- When inspection_pair is BE and relationship is disconnected, add track BE (evidence: R02-003)
- When inspection_pair is BE and relationship is connected, add track DE (evidence: R02-005)
- When inspection_pair is BE and relationship is directly connected, remove track AE (evidence: R02-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules R02-003 and R02-005: K3 adds BE when BE is disconnected (R02-003) vs. adds DE in all cases (R02-005). Observed transitions show BE is added when disconnected and DE is added when connected, resolving the conflict by prioritizing the relationship-based condition over the universal DE addition.
