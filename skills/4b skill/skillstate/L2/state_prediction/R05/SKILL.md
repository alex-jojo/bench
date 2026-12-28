# One-Step State Transitions

## Action "K1"

- When inspection_pair is AB and AB is present (direct), add DE (evidence: R05-005)
- When inspection_pair is AB and AB is not present (disconnected), add AB (evidence: R05-001)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between R05-001 and R05-005: R05-001 claims AB is always added, while R05-005 claims DE is added when AB is present. Training data shows both scenarios, indicating ambiguity in the rule's scope.

## Action "K2"

- When CD is directly connected (present in before state), remove CD (evidence: R05-009)
- When CD is not directly connected, add BC (evidence: R05-002)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for R05-007 (removing AE if present) is not directly relevant to the K2 action's logic, as it pertains to a different inspection pair (AE) and is not part of the same relationship evaluation for CD.

## Action "K3"

- When BE is disconnected (no direct track between B and E), add CE (evidence: R05-004)
- When BE is connected (direct track between B and E), remove BE (evidence: R05-003)
- When BD is present in the before state, remove BD (evidence: R05-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules between R05-003 and R05-004: R05-003 claims to remove BE when connected, but R05-004 claims to add CE when disconnected. However, the observed transitions in R05-004 consistently show CE addition when BE is disconnected, and R05-003's transitions show BE addition when disconnected, which conflicts with the skill. The recorded results (transitions) override the skill in R05-003, so the correct rule is derived from R05-004.
