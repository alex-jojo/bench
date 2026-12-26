# Complete skill directory

## File SKILL.md

---
name: r08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.


### Strict Track Targeting Rules
- Each button press must modify **only** the track specified in `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE). Edits to other tracks are invalid.
- The same button must always target its assigned track, regardless of the pre-press state. Do not infer or modify unrelated tracks based on current map state.


### Inspection Pair Edit Rules
For each button press:
1. **Identify the inspection pair** (e.g., K2 → CD)
2. **Determine their pre-press relationship** (direct/indirect/disconnected)
3. **Apply the rule from this table**:

| Button | Relationship     | Action       | Target Track |
|--------|------------------|--------------|--------------|
| K1     | disconnected     | Add track    | AB           |
| K1     | direct           | Remove track | AB           |
| K2     | disconnected     | Add track    | CD           |
| K2     | direct           | Add track    | AC           |
| K3     | disconnected     | Remove track | AD           |
| K3     | direct           | Remove track | BE           |

4. **Ignore all other tracks** – edits must only affect the inspection pair's track as per the table above.


### Rule Application Checklist
1. **Identify the inspection pair's relationship** (direct/indirect/disconnected) first
2. **For direct relationships**: Remove the track between the inspection pair's stations (unless overridden by observed patterns)
3. **For indirect/disconnected relationships**: Add the direct track between the inspection pair's stations (or apply observed exceptions)
4. **Never edit tracks outside the inspection pair's relationship**
5. Verify the target track matches the inspection pair before applying the edit
6. Cross-reference the inspection pair's stations with the target track
7. Confirm the relationship type matches the rule's condition
8. If uncertain, default to adding the direct track between the inspection pair


## Rule Application Guidelines

See [references/transition-rule-evidence.md](references/transition-rule-evidence.md) for the exact rule table mapping relationships to actions for each inspection pair.

## File references/transition-rule-evidence.md

# Transition Rule Evidence

**Rule Table**:
- K1 (AB):
  - Direct → Remove AB (observed in H10: AB direct → -AB)
  - Indirect/Disconnected → Add AB (observed in H10: AB disconnected → +AB)
- K2 (CD):
  - Direct → Add AC (observed in H10: CD direct → +AC)
  - Indirect → Add track connecting C/D to closest disconnected station
  - Disconnected → Add CD (observed in H19: CD disconnected → +CD)
- K3 (BE):
  - Direct → Remove BE (observed in H10: BE direct → -BE)
  - Disconnected → Remove AD (observed in H19: BE disconnected → -AD)
  - Indirect → Add track connecting B/E to closest disconnected station

