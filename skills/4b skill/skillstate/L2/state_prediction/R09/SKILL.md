# One-Step State Transitions

## Action "K1"

- When AB is directly connected (present in before state), Add DE, remove AE (evidence: R09-005, R09-007)
- When AB is not directly connected (not present in before state), Add AB (evidence: R09-001)

The effect is unknown when no single branch applies.

## Action "K2"

- When inspection_pair_CD_relationship is 'indirect', add track 'AC' (evidence: R09-002)
- When inspection_pair_CD_relationship is 'disconnected', add track 'BD' (evidence: R09-003)
- When inspection_pair_CD_relationship is 'direct', remove track 'CD' (evidence: R09-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules for K2 when CD is 'indirect' and 'disconnected' may overlap in states where CD's relationship is ambiguous, but the problem states that the same button and relationship always select the same edit, ensuring no overlap.

## Action "K3"

- When BE is indirectly connected (no direct track, but connected via other stations), remove BC (evidence: R09-008)
- When BE is not present, add BE (evidence: R09-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules R09-004 and R09-006 suggest adding BE or removing AD, but the same button and relationship must select a single edit. The observed transitions for R09-008 consistently remove BC when BE is indirectly connected, which aligns with the 'indirect' relationship condition. However, R09-004's 'add BE' rule applies when BE is absent, which is a separate condition. The conflict between these rules is resolved by prioritizing the 'indirect' relationship-based rule (R09-008) as it directly targets the inspection pair BE's relationship, while R09-004's 'add BE' rule is context-dependent on BE's presence. The 'remove AD' rule in R09-006 is unrelated to the inspection pair BE and is thus excluded.
