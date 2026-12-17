# One-Step State Transitions

## Action "K1"

- When AB not in before, add AB (evidence: R04-001)
- When AB in before and AD in before, remove AD (evidence: R04-007)
- When AB in before and AD not in before, add CE (evidence: R04-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting effects for AB present: adding CE (R04-004) and removing AD (R04-007) may interact when both AB and AD are present. The exact priority between adding CE and removing AD is not fully resolved by the training data.

## Action "K2"

- When the inspection pair CD is disconnected, add track CD (evidence: R04-003)

The effect is unknown when no single branch applies.

### Unresolved

- The effect of removing BD when CD is not present (R04-008) conflicts with the direct addition of CD (R04-003). The training data does not conclusively resolve whether both actions occur simultaneously or if one overrides the other. The presence of multiple rules for the same action suggests ambiguity in the state transitions.

## Action "K3"

- When BE is present in the before state, remove BE from the track list (evidence: R04-009)
- When BE is not present and the stations B and E are disconnected, add AC to the track list (evidence: R04-002)
- When BE is not present and the stations B and E are connected (indirectly), no change (evidence: R04-002)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for adding AC when BE is disconnected may not be consistently applicable across all states. Some transitions in R04-002 show AC being added even when BE is indirectly connected, suggesting ambiguity in the condition for adding AC.
