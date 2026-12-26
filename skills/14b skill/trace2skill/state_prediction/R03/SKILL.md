# Complete skill directory

## File SKILL.md

---
name: r03-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Relationship-Specific Transition Rules

1. **Verify the pre-press relationship** between the inspection pair's stations (e.g., AB for K1) using the `before` state. Determine if they are *direct* (track exists), *indirect* (connected via other stations), or *disconnected* (no route).

2. **Apply the rule table** based on the relationship:
   - *Disconnected*: Add the inspection pair's direct track (e.g., CD for K2, BE for K3).
   - *Direct*: Remove the inspection pair's existing track (e.g., AB for K1).
   - *Indirect*: No edit is required (tracks remain unchanged).

3. **Target specificity**: Edits must only affect the inspection pair's stations (e.g., BE for K3, not DE). Unrelated track modifications invalidate the action.

4. **Action consistency**: The same button must produce the same edit for the same relationship across all states (e.g., K3 always adds BE when disconnected).

### Step-by-Step Inspection Process

1. **Identify the inspection pair** for the pressed button using `inspection_pairs`.
2. **Check the pre-press relationship** between the pair's stations (direct/indirect/disconnected).
3. **Apply the rule**:
   - If disconnected: add the inspection pair's track.
   - If direct: remove the inspection pair's track.
   - If indirect: do not modify the inspection pair's track.
4. **Only modify the inspection pair's track**; ignore all other tracks.
5. The same button+relationship combination must consistently apply the same operation (e.g., K1 on disconnected always adds AB).

### Specific Action Rules for Inspection Pairs

- **K1 (AB)**:
  - Direct: Remove AB
  - Disconnected: Add AB
  - Indirect: Preserve existing connections (e.g., via D or E)

- **K2 (CD)**:
  - Direct: Remove CD
  - Disconnected: Add CD
  - Indirect: Avoid disrupting paths through other stations (e.g., C-E-D)

- **K3 (BE)**:
  - Direct: Remove BE
  - Disconnected: Add BE
  - Indirect: Maintain existing connections (e.g., B-D-E)

### Strict Targeting Enforcement

When applying a rule, strictly target only the track specified by the inspection pair. Ignore all other tracks. For example, pressing K3 (BE) must only affect the BE track, even if other tracks exist. Validate that your edit matches the inspection pair's stations exactly before making any changes.

### Validation Checkpoints

After applying an edit:
- Confirm the edit target matches the inspection pair's specific track (e.g., K3=BE, not BD)
- Ensure the operation (add/remove) aligns with the pre-press relationship
- Verify all required goal tracks (e.g., DE) are present in the final state
- For indirect relationships, confirm no existing paths between the pair's stations are disrupted

For detailed examples of relationship-to-operation mappings and failure patterns, see [references/transition-rules.md](references/transition-rules.md).


## File references/transition-rules.md

---
name: transition-rules-examples
description: Concrete examples of relationship-to-operation mappings
---

### Relationship-to-Operation Mapping Table

| Pre-Press Relationship | Inspection Pair | Required Operation | Target Track |
|------------------------|-----------------|--------------------|--------------|
| Direct                 | AB              | Remove AB          | AB           |
| Indirect               | CD              | No change          | CD           |
| Disconnected           | BE              | Add BE             | BE           |

### Common Failure Patterns

**Error Type 1: Misaligned Target**  
- *Scenario*: K1 (AB) is direct, but AD is removed  
- *Fix*: Only AB should be modified  

**Error Type 2: Ignoring Goal Tracks**  
- *Scenario*: Goal requires DE but it's never added  
- *Fix*: Explicitly add DE in final step if missing  

### Success Case Example
Instance H14:  
1. Initial state: AB present (direct) → Remove AB  
2. BE disconnected → Add BE  
3. Goal requires DE → Add DE explicitly

