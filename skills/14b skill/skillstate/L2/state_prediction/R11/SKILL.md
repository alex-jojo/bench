# One-Step State Transitions

## Action "K1"

- When AB is direct, remove AB (evidence: R11-006)
- When AB is indirect, add BE (evidence: R11-003)
- When AB is disconnected, remove CD if present (evidence: R11-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules based on AB's relationship state. Three distinct effects apply depending on whether AB is direct, indirect, or disconnected. The rule requires conditional logic not fully expressible in the schema.

## Action "K2"

- When inspection_pair_CD_relationship == 'disconnected', add track CD (evidence: R11-004)
- When inspection_pair_CD_relationship == 'direct', remove track AD if present (evidence: R11-007)
- When inspection_pair_CD_relationship == 'indirect', unresolved (evidence: R11-005)

The effect is unknown when no single branch applies.

### Unresolved

- R11-005

## Action "K3"

- When /value/BE, add AC (evidence: R11-001)
- When /value/BE and connected(B,E) via indirect, remove CE if present (evidence: R11-009)
- When /value/BE and not connected(B,E), add AE (evidence: R11-002)

The effect is unknown when no single branch applies.
