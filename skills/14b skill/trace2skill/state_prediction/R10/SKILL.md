# Complete skill directory

## File SKILL.md

---
name: r10-next-state
description: Predict the complete state after one action.
---

## Transition rules

### Workflow for Button Press Actions
1. **Identify the inspection pair** from the button's `inspection_pairs` mapping (e.g., K2 → CD)
2. **Determine the pre-press relationship** (direct/indirect/disconnected) of the inspection pair:
   - **Direct**: Track exists between the pair (e.g., CD is present)
   - **Disconnected**: No route exists between the pair (e.g., BE has no connection)
   - **Indirect**: Stations are connected through other stations (e.g., BE via C/D)
3. **Apply the rule table** (see [references/transition-rules.md](references/transition-rules.md)) for [button][relationship] to get the operation (add/remove) and target track (always the inspection pair's track)
4. **Execute the edit** only on the identified track, ignoring all others
5. **Validate** by comparing the before/after state against the rule's expected effect

### Inspection Protocol
- **K1 (AB)**:
  - *direct*: Remove AB
  - *indirect*: Add shortest path (e.g., BD)
  - *disconnected*: Add direct AB
- **K2 (CD)**:
  - *direct*: Remove CD
  - *indirect*: Add shortest path (e.g., BC)
  - *disconnected*: Add direct CD
- **K3 (BE)**:
  - *direct*: No change
  - *indirect*: Add shortest path (e.g., BC)
  - *disconnected*: Add direct BE

### Validation and Goal-State Checks
After each action, ensure:
1. Only the inspection pair's track is modified (e.g., K3 → BE, not AD)
2. The resulting state matches the rule table's expected outcome (e.g., removing CD if direct, adding BE if disconnected)
3. No further edits are made once the goal is achieved

> See [references/transition-rules.md](references/transition-rules.md) for relationship-specific examples and rule table lookups. For unresolved K2 behavior, see [references/k2-inconsistency.md](references/k2-inconsistency.md).


## File references/k2-inconsistency.md

---
name: k2-inconsistency
description: Documenting K2's variable behavior when CD is disconnected
---

## K2 Inconsistency Pattern

When CD is disconnected, K2 exhibits non-deterministic track edits:
- Removes CD (step 1)
- Adds BC (step 4)
- Removes DE (step 5)

This violates the rule that the same button/relationship must select the same edit. Agents should treat K2's target track selection as unpredictable in this state and validate post-action maps rigorously.

## File references/transition-rules.md

---
name: transition-rules
description: Complete rule table for action outcomes and examples
---

## Rule Table

| Button | Relationship | Operation | Target Track | Example |
|--------|--------------|-----------|--------------|---------|
| K1     | direct       | remove    | AB           | K1 (AB) with direct → remove AB |
| K1     | indirect     | add       | BD           | K1 (AB) with indirect → add BD |
| K1     | disconnected | add       | AB           | K1 (AB) with disconnected → add AB |
| K2     | direct       | remove    | CD           | K2 (CD) with direct → remove CD |
| K2     | indirect     | add       | BC           | K2 (CD) with indirect → add BC |
| K2     | disconnected | add       | CD           | K2 (CD) with disconnected → add CD |
| K3     | direct       | no change | -            | K3 (BE) with direct → no change |
| K3     | indirect     | add       | BC           | K3 (BE) with indirect → add BC |
| K3     | disconnected | add       | BE           | K3 (BE) with disconnected → add BE |

## Common Errors to Avoid
- ❌ Modifying tracks outside the inspection pair (e.g., K2 → CD, not AD)
- ❌ Adding a track when the relationship is 'direct'
- ❌ Removing a track when the relationship is 'disconnected'

## Inspection Pair Limitations
Only tracks associated with inspection pairs (AB, CD, BE) can be edited. Tracks like BC cannot be modified through any action.

