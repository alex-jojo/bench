# One-Step State Transitions

## Action "K1"

- When AB is indirect, add AB (evidence: R09-001)
- When AB is direct, add DE (evidence: R09-005)
- When AB is disconnected, remove AE (evidence: R09-007)

The effect is unknown when no single branch applies.

## Action "K2"

- When CD is present (direct), remove CD (evidence: R09-009)
- When CD is not present, if C and D are disconnected, add BD; else, add AC (evidence: R09-002, R09-003)

The effect is unknown when no single branch applies.

### Unresolved

- Determining whether C and D are disconnected or indirectly connected requires path analysis of the before state's track list, which is not explicitly provided in the input. The rule assumes that when CD is absent, the addition of AC or BD depends on the presence of indirect paths, but this cannot be definitively verified from the given data alone.

## Action "K3"

- When BE is absent and B-E are disconnected, Add BE (evidence: R09-004)
- When BE is not present but B-E are indirectly connected, Remove AD (evidence: R09-006)
- When BE is present (direct), Remove BC (evidence: R09-008)

The effect is unknown when no single branch applies.

### Unresolved

- Determining indirect connectivity requires checking if B and E are connected via other stations, which depends on the full track configuration not explicitly defined in the rule.
