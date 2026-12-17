# One-Step State Transitions

## Action "K1"

- When AB not in before, add AB (evidence: R09-001)
- When DE not in before, add DE (evidence: R09-005)
- When AE in before and AB not in before, remove AE (evidence: R09-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting effects on AB in R09-001 and R09-007
- Ambiguity in DE addition dependency on AB state
- AE removal condition may depend on AB state

## Action "K2"

- When CD is present in before, remove CD (evidence: R09-009)
- When CD is not present in before, no change (evidence: R09-009)

The effect is unknown when no single branch applies.

## Action "K3"

- When track BE is absent, add BE (evidence: R09-004)
- When track AD is present, remove AD (evidence: R09-006)
- When track connects B to station not in BE, remove track (evidence: R09-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting hypotheses about the exact effect of K3: R09-004 (toggles BE), R09-006 (removes AD), and R09-008 (removes B-to-non-BE tracks). The training data shows multiple effects, but no single rule explains all transitions consistently.
