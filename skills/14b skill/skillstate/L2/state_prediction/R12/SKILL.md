# One-Step State Transitions

## Action "K1"

- When inspection_pair AB has direct relationship, remove BE from state (evidence: R12-007)
- When inspection_pair AB has indirect relationship, add AB to state (evidence: R12-001)
- When inspection_pair AB has disconnected relationship, add AE to state (evidence: R12-003)

The effect is unknown when no single branch applies.

## Action "K2"

- When CD is present in before, remove CD (evidence: R12-005, R12-008)
- When CD is not present in before, if AC is present, remove AC; else add CD (evidence: R12-005, R12-006)
- When CD is not present and AC is not present, add CD (evidence: R12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Determining whether CD is indirectly connected (requires path analysis not explicitly provided in state data)

## Action "K3"

- When BE is present in the before state, Add AD to the state (evidence: R12-002)
- When BE is not present and there is no path between B and E, Add BD to the state (evidence: R12-004)
- When BE is not present but there is a path between B and E through other stations, Remove CE if it exists in the state (evidence: R12-009)

The effect is unknown when no single branch applies.

### Unresolved

- Determining whether BE is indirect (connected via other stations) or disconnected (no path) requires checking connectivity, which is not explicitly stated in the state data. This may introduce ambiguity in applying the rule when BE is not present but the path status is unclear.
