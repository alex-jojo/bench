# One-Step State Transitions

## Action "K1"

- When AB not in before, add AB (evidence: R02-001)
- When AB in before, leave unchanged (evidence: R02-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about track CD (R02-004) and track CE (R02-009) for action K1, which should only affect AB based on inspection_pairs. These may represent errors in training data or unrelated actions.

## Action "K2"

- When CD is present, remove CD (evidence: R02-008)
- When CD is absent, add BC (evidence: R02-002)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting evidence between R02-002 (adds BC) and R02-008 (removes CD) when CD's state is unknown. Indirect connections in R02-002 show inconsistent outcomes. AD removal in R02-006 is not explained by inspection pair CD.

## Action "K3"

- When action is K3, add track DE (evidence: R02-005)

The effect is unknown when no single branch applies.

### Unresolved

- The inspection pair BE is associated with the action K3, but the observed effect consistently adds track DE instead of BE. This discrepancy may indicate an unobserved interaction or an implicit mapping between the inspection pair and the target track. The rule derived from the most consistent transitions (R02-005) assumes DE is the target track, but the relationship between BE and DE remains ambiguous.
