# One-Step State Transitions

## Action "K1"

- When inspection pair AB is disconnected, remove CE if present (evidence: R02-009)
- When inspection pair AB is not present but connected indirectly, add AB (evidence: R02-001)
- When inspection pair AB is present (direct), add CD (evidence: R02-004)

The effect is unknown when no single branch applies.

## Action "K2"

- When direct, remove CD (evidence: R02-008)
- When indirect, remove AD if present (evidence: R02-006)
- When disconnected, add BC (evidence: R02-002)

The effect is unknown when no single branch applies.

## Action "K3"

- When BE is disconnected (no route exists between B and E), Add track BE (evidence: R02-003)
- When BE is indirectly connected (path exists but no direct BE track), Add track DE (evidence: R02-005)
- When BE is directly connected (BE exists in before state), Remove track AE if present (evidence: R02-007)

The effect is unknown when no single branch applies.

### Unresolved

- The exact edit depends on the pre-press relationship of BE, which must be determined from the before state. The three branches are mutually exclusive and cover all possible scenarios based on the relationship classification (direct, indirect, disconnected).
