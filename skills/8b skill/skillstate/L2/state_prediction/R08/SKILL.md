# One-Step State Transitions

## Action "K1"

- When inspection_pair_AB, toggle_AB (evidence: R08-001)
- When AB_disconnected, add_CE (evidence: R08-004)
- When AB_present, remove_BD (evidence: R08-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K1: R08-001 (toggles AB), R08-004 (adds CE when AB disconnected), and R08-008 (removes BD when AB present). No single rule consistently explains all observed transitions without ambiguity.

## Action "K2"

- When the before state contains the track DE, no change (evidence: R08-005)
- When the before state does not contain the track DE, add the track DE (evidence: R08-005)

The effect is unknown when no single branch applies.

### Unresolved

- The presence of other tracks like AC or BC in some transitions suggests additional conditions not captured by this rule. Further analysis is needed to determine if these are exceptions or part of a more complex interaction.

## Action "K3"

- When BE exists in before state, remove BE (evidence: R08-009)
- When BE does not exist in before state, no change (evidence: R08-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about CD modifications in R08-003 are attributed to unrelated edits, preserving the validity of BE-specific targeting in R08-009.
