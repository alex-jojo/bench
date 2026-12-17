# One-Step State Transitions

## Action "K1"

- When AB is present in the before state, remove AB (evidence: R11-006)
- When AB is not present in the before state, add BE (evidence: R11-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules R11-006 and R11-008 suggest CD removal, but inspection pair AB indicates the edit should target AB. The action K1's effect depends on AB's presence, not CD's.

## Action "K2"

- When CD not in before and C and D are connected, add CD (evidence: R11-004)
- When CD not in before and C and D are disconnected, add DE (evidence: R11-005)
- When CD in before and AD in before, remove AD (evidence: R11-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules apply when CD is not present and C/D connectivity varies. Training data does not definitively resolve whether CD or DE should be added in all disconnected cases.

## Action "K3"

- When BE is present, add AC (evidence: R11-001)
- When CE is present, remove CE (evidence: R11-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about AE addition when BE is disconnected (R11-002) cannot be resolved without additional data.
