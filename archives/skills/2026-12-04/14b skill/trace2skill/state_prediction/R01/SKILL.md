# Complete skill directory

## File SKILL.md

---
name: r01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Button-Track Mapping Enforcement
Each button press must only affect the track explicitly assigned to that button via `inspection_pairs`. For example:
- **K1** (AB) must toggle AB only
- **K2** (CD) must toggle CD only
- **K3** (BE) must toggle BE only
Verify the button's assigned pair before making any track modifications. Deviations (e.g., K2 modifying BC instead of CD) are errors.

### Verification Steps
1. Confirm the button's assigned pair (e.g., K1 → AB)
2. Check if the modified track matches this pair exactly
3. Reject any addition/removal of tracks outside this pair

**Validation Against Inspection Pairs**: Before applying a change, cross-check the button's inspection pair (from inspection_pairs) with the track being modified. If they do not match, the action is invalid. Example failure: Pressing K1 (AB) but modifying AE is invalid.

### Toggle Logic for Assigned Pairs
When processing a button press:
1. Check if the assigned track exists in the pre-action state.
2. If absent: add the track to the after state.
3. If present: remove the track from the after state.
4. Leave all other tracks unchanged, regardless of their pre-action state.

### Connection-State Strategies
- **Direct Connection Strategy**: When the assigned pair is **disconnected**, add a direct track between them to achieve progress toward the goal (e.g., pressing K3 to connect BE when disconnected).
- **Simplification Strategy**: When the assigned pair is **directly connected**, remove tracks connected to one station to simplify the map and enable indirect connections (e.g., pressing K2 to remove CD when CD is directly connected).
- **Streamlining Strategy**: When the assigned pair is **indirectly connected**, modify unrelated tracks to reduce complexity or enable new paths (e.g., pressing K1 to remove CD when AB is indirectly connected).

### Goal-Oriented Adjustments
- **Indirect Addition Rule**: A button press may add tracks outside its inspection pair if required to achieve the goal (e.g., K2 adding AD when CD is the pair).
- **Goal-Driven Additions**: Buttons may add tracks outside their inspection pair if required to reach the goal state. In H06, K2 (CD) added BC/AD and K1 (AB) added AE to achieve connectivity.

### Iterative Optimization
- **Iterative Pruning Strategy**: Systematically press buttons to remove non-goal tracks (e.g., removing BE, AB, DE through repeated button presses).
- **Iterative Elimination**: Remove one redundant track at a time across multiple steps to avoid overcomplicating the map.
- **Iterative Adjustments**: Multiple steps are often needed. H06 required sequential removals (AB, BE) and additions (BC, AE, AD) to complete the map.

See [references/inspection-pair-mapping.md](references/inspection-pair-mapping.md) for detailed examples of valid transitions for each button.


## File references/inspection-pair-mapping.md

---
name: inspection-pair-mapping
description: Detailed examples of button-track interactions
---

## Inspection Pair Mapping Rules

Each button press **only** affects the track in `inspection_pairs` for that button:

### K1 (AB)
- **Before**: AB absent → Add AB
- **Before**: AB present → Remove AB
- ❌ Invalid: Adding/removing AE, AC, AD, etc.

### K2 (CD)
- **Before**: CD absent → Add CD
- **Before**: CD present → Remove CD
- ❌ Invalid: Adding/removing CA, DA, CE, etc.

### K3 (BE)
- **Before**: BE absent → Add BE
- **Before**: BE present → Remove BE
- ❌ Invalid: Adding/removing BD, AE, DE, etc.

## Common Failure Patterns
- Confusing K1 (AB) with K3 (AE) in step 4 of H17
- Toggling DE instead of BE when K3 was pressed
- Adding AD instead of CD when K2 was pressed

