# One-Step State Transitions

## Action "K1"

- When AB is present in before, add CE (evidence: R04-004)
- When AB is absent and AD is present in before, remove AD (evidence: R04-007)
- When AB is absent and AD is absent in before, add AB (evidence: R04-001)

The effect is unknown when no single branch applies.

### Unresolved

- The 'when' conditions rely on indirect connectivity checks which cannot be fully represented in the schema. The rules assume AB's presence/absence and AD's presence/absence to approximate relationship states, but actual connectivity may vary.

## Action "K2"

- When CD is direct, remove AB (evidence: R04-006)
- When CD is indirect and BD is present, remove BD (evidence: R04-008)
- When CD is not direct, add CD (evidence: R04-003)

The effect is unknown when no single branch applies.

## Action "K3"

- When BE is direct, remove BE (evidence: R04-009)
- When BE is indirect, add AC (evidence: R04-002)
- When BE is disconnected, add DE (evidence: R04-005)

The effect is unknown when no single branch applies.

### Unresolved

- The rule requires conditional logic based on BE's relationship, which cannot be fully captured in the JSON schema. The exact condition for each edit depends on the pre-press relationship of BE (direct, indirect, disconnected), but the schema does not support nested conditions or dynamic evaluation of the relationship state.
