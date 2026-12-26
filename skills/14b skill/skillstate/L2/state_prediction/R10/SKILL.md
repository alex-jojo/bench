# One-Step State Transitions

## Action "K1"

- When AB is not present, add AB (evidence: R10-001)
- When AB is present, remove AE (evidence: R10-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting transitions in R10-004 where BD is added when AB is not present, which may not align with the inspection pair AB's relationship. These cases are not fully explained by the derived rule.

## Action "K2"

- When the inspection pair CD is disconnected (no direct or indirect connection between C and D), add track BC (evidence: R10-003)
- When the inspection pair CD is direct (CD is present), remove track CD (evidence: R10-008)
- When the inspection pair CD is indirect (connected through other stations but no direct track), remove track DE (evidence: R10-009)

The effect is unknown when no single branch applies.

## Action "K3"

- When BE is present in before state and AC is not present, add AC to state (evidence: R10-002)
- When BE is not present in before state and B is connected to network, add BE to state (evidence: R10-005)
- When BE is disconnected (no path between B and E), remove AD from state if present (evidence: R10-006)

The effect is unknown when no single branch applies.

### Unresolved

- Determining B's connectivity to the network requires path analysis not directly available in state data. Connectivity tests (e.g., B being connected) may require checking for any track involving B, which introduces ambiguity in distinguishing between indirect and disconnected states.
