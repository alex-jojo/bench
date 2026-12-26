---
name: r06-next-state
description: Predict the complete state after one action.
---

## Transition rules

## Transition rules

### Inspection Pair Handling and Edit Rules

**Step-by-Step Workflow**:
1. **Identify the inspection pair** using `inspection_pairs` (e.g., K1=AB, K2=CD, K3=BE).
2. **Classify the pre-press relationship**:
   - *Direct*: Track exists between the pair.
   - *Indirect*: Connected via other stations.
   - *Disconnected*: No connection exists.
3. **Apply relationship-specific edits**:
   - *Disconnected*: **Add** the inspection pair's track (e.g., add BE for K3 when B/E are disconnected).
   - *Indirect*: **Remove** one track from the indirect path (e.g., remove AC/AD/DC for K2 if C/D are connected through A).
   - *Direct*: **Remove** the inspection pair's track.
4. **Strict Targeting**: Only modify the inspection pair's assigned track (e.g., AB for K1, CD for K2, BE for K3). **Never edit unrelated tracks** (e.g., adding DE when K2 is pressed).
5. **Validate**: Confirm the edit matches the rule table's operation for the identified relationship.

### Button-Specific Transition Rules

| Button | Relationship | Action | Target Track |
|--------|--------------|--------|--------------|
| K1     | direct       | remove | AB           |
| K1     | indirect     | add    | CD           |
| K1     | disconnected | add    | AB           |
| K2     | direct       | remove | CD           |
| K2     | indirect     | remove | AC/AD/DC     |
| K2     | disconnected | add    | DE           |
| K3     | direct       | remove | BE           |
| K3     | indirect     | add    | BE           |
| K3     | disconnected | add    | BE           |

### Critical Constraints
1. **Strict targeting**: Edits must target the inspection pair's stations exclusively (e.g., K2 always affects CD, not DE or AC).
2. **Toggle logic**: If the inspection pair's track exists in the before state, remove it; if absent, add it.
3. **Validation**: Before applying an edit, verify the inspection pair matches the button's mapping (e.g., K1=AB, K2=CD, K3=BE).
4. **Indirect handling**: For indirect relationships, document the state in analysis but make no changes.
5. **Relationship-driven edits**: The same button and relationship must always apply the same edit (e.g., K1 with disconnected AB → add AB every time).
