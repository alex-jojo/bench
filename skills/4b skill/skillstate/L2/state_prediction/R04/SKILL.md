# One-Step State Transitions

## Action "K1"

- When the inspection pair AB is not directly connected (AB not present), add the track AB to the track list (evidence: R04-001)
- When the inspection pair AB is directly connected (AB present), remove the track AD from the track list (evidence: R04-007)

The effect is unknown when no single branch applies.

### Unresolved

- The rule for adding CE (R04-004) conflicts with the K1 action's focus on AB. This rule is set aside as it applies to a different inspection pair (CE) and contradicts the requirement that the same button and relationship select the same edit.

## Action "K2"

- When the relationship of CD before the press is disconnected, add the track CD to the map (evidence: R04-003)
- When the relationship of CD before the press is direct, remove the track AB from the map (evidence: R04-006)
- When the relationship of CD before the press is indirect, remove the track BD from the map (evidence: R04-008)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules (R04-003, R04-006, R04-008) suggest multiple possible edits for K2 based on CD's pre-press relationship. The training data shows inconsistent behavior (e.g., CD being added when disconnected, AB being removed when direct, BD being removed when indirect), but the same button and relationship are supposed to select the same edit. This ambiguity requires further clarification to resolve conflicting conditions.

## Action "K3"

- When BE is present in the before state, remove BE (evidence: R04-009)
- When BE is indirectly connected (no direct track but connected via others), add AC (evidence: R04-002)
- When BE is disconnected (no route connects B and E), add DE (evidence: R04-005)

The effect is unknown when no single branch applies.

### Unresolved

- Conflicting rules in R04-002 and R04-005 when BE's status is ambiguous (e.g., BE is indirectly connected but also disconnected in some states).
