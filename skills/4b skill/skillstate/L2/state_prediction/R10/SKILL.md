# One-Step State Transitions

## Action "K1"

- When AB is present in the before state, Remove AE (evidence: R10-007)
- When AB is not present in the before state, Add AB (evidence: R10-007)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting claims in cross_feedback about whether AB's absence triggers AB addition or BD addition (R10-001 vs R10-004), but R10-004 is invalid as it edits BD instead of AB.

## Action "K2"

- When inspection_pair is CD and pre-press relationship is disconnected, add track BC (evidence: R10-003)
- When inspection_pair is CD and CD is present in before state, remove track CD (evidence: R10-008)
- When inspection_pair is CD and pre-press relationship is indirect, remove track DE (evidence: R10-009)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting conditions between R10-008 and R10-003 when CD is both present and disconnected (though logically impossible as 'disconnected' implies absence).

## Action "K3"

- When inspection_pair is BE and BE is present in the before state, add AC to the track list (evidence: R10-002)
- When inspection_pair is BE and BE is not present in the before state, add BE to the track list (evidence: R10-005)
- When inspection_pair is BE and BE is indirectly connected (no direct track but connected via other stations), remove AD from the track list (evidence: R10-006)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (R10-002 and R10-005) suggest that K3 may add AC or BE depending on the state of BE, violating the constraint that the same button and relationship always select the same edit. The training data shows both effects, but the problem statement requires consistency. This ambiguity remains unresolved.
