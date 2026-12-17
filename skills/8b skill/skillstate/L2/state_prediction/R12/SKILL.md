# One-Step State Transitions

## Action "K1"

- When AB not in before, add AB (evidence: R12-001)
- When BE in before, remove BE (evidence: R12-007)
- When any track involving E in before, add AE (evidence: R12-003)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting effects observed for K1: toggling AB, removing BE, and adding AE. The exact rule depends on the state, but the primary effect is toggling AB as per the inspection pair.

## Action "K2"

- When CD is present in the before state, remove CD (evidence: R12-008)
- When CD is absent in the before state, add CD (evidence: R12-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting effects in R12-006 suggest potential unintended interactions with other tracks (e.g., AC removal), but these are not directly tied to the inspection pair CD. The core toggle behavior for CD remains consistent across R12-005 and R12-008.

## Action "K3"

- When CE is present in before, remove CE (evidence: R12-009)
- When true, add BD (evidence: R12-004)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims about adding AD (R12-002) vs. BD (R12-004) when BE is present. Training data shows BD is consistently added across all K3 transitions, while AD appears only in specific cases with BE. The rule prioritizes BD addition as the primary effect, with CE removal as a conditional secondary effect.
