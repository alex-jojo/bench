# One-Step State Transitions

## Action "K1"

- When AB is direct, remove AD (evidence: R03-005)
- When AB is indirect, remove BE (evidence: R03-008)
- When AB is disconnected, add AC (evidence: R03-001)

The effect is unknown when no single branch applies.

## Action "K2"

- When inspection_pair CD is direct (track CD is present), add AE to the state (evidence: R03-002)
- When inspection_pair CD is disconnected (no route between C and D), add CD and remove BD from the state (evidence: R03-003, R03-007)

The effect is unknown when no single branch applies.

### Unresolved

- The effect of K2 when inspection pair CD is in an indirect state (connected via other stations) is not determined by the provided training data.

## Action "K3"

- When BE is direct, remove BE from state (evidence: R03-009)
- When BE is indirect, remove BC from state (evidence: R03-006)
- When BE is disconnected, add DE to state (evidence: R03-004)

The effect is unknown when no single branch applies.
