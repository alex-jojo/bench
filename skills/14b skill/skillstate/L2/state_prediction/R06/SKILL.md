# One-Step State Transitions

## Action "K1"

- When AB is direct, remove AE (evidence: R06-008)
- When AB is indirect, add CD (evidence: R06-004)
- When AB is disconnected, add AB (evidence: R06-001)

The effect is unknown when no single branch applies.

## Action "K2"

- When CD is direct, add BC (evidence: R06-002)
- When CD is disconnected, add DE if DE is not present, else remove AC if present (evidence: R06-005, R06-006)
- When CD is disconnected and AC is present, remove AC (evidence: R06-006)
- When CD is disconnected and DE is not present, add DE (evidence: R06-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting conditions when CD is disconnected: adding DE and removing AC may not be mutually exclusive in some cases. The data does not cover all combinations, leading to uncertainty in the exact priority of operations.

## Action "K3"

- When BE is present in before, remove BE (evidence: R06-003, R06-009)
- When BE is absent in before, add BE (evidence: R06-003)
- When BE is disconnected and AD is present, remove AD (evidence: R06-007)
- When BE is disconnected and AD is absent, no change (evidence: R06-007)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for removing AD when BE is disconnected is not consistently supported by all transitions. Some cases show AD removal under these conditions, but others do not, indicating potential exceptions or missing data.
