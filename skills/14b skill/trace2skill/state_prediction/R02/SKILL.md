# Complete skill directory

## File SKILL.md

---
name: r02-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Strict Button-Track Mapping
Each button press must exclusively affect the track specified in inspection_pairs:
- **K1** → AB
- **K2** → CD
- **K3** → BE
No other tracks may be modified.

### Toggle Mechanics
1. Verify the assigned track's presence in the `before` state
2. If absent: add it in the `after` state
3. If present: remove it in the `after` state
4. All other tracks remain unchanged

### Validation Checkpoints
- Confirm the pressed button matches its assigned pair (e.g., K2 → CD)
- Ensure only the assigned track's state changes
- Validate toggle logic matches the track's pre-action presence/absence
- Cross-reference with inspection_pairs to prevent misassociation

**Classify Pair State Before Toggling**
- Determine if the inspection pair is direct (track exists), indirect (connected via other stations), or disconnected (no route) before applying the action.
- Toggle the track based on classification: remove if direct, add if disconnected.

### State-Dependent Track Edits
- **Add Direct Track When Pair is Disconnected**: If the assigned pair (e.g., BE) is disconnected, pressing the button adds a direct track between them. Verify the pre-action state shows no connection.
- **Remove Direct Track When Pair is Connected**: If the assigned pair (e.g., CD) has a direct track, pressing the button removes it. Confirm the pre-action state shows a direct connection.
- **Indirect Connection Handling**: When the assigned pair is indirectly connected, the button press may add the direct track to simplify the network.

- [transition-rules](references/transition-rules.md)


## File references/transition-rules.md

---
name: transition-rules-examples
description: Examples of correct/incorrect button-track mappings and validation
---

## Table of Contents
1. [Correct Button Actions](#correct)
2. [Invalid Button Actions](#invalid)
3. [Goal Feasibility Checks](#feasibility)

### Correct Button Actions <a name="correct"></a>
- **K1 pressed**: Toggle AB only. Example: If AB was absent, add it; if present, remove it.
- **K2 pressed**: Toggle CD only. Example: CD's presence is inverted.

### Invalid Button Actions <a name="invalid"></a>
- **K1 pressed but CD modified**: Violates `inspection_pairs` mapping (K1 → AB only).
- **K3 pressed but AE modified**: BE is K3's pair; AE is not in `inspection_pairs`.

### Goal Feasibility Checks <a name="feasibility"></a>
- **Valid Goal**: Requires tracks in `inspection_pairs` (e.g., AB, CD, BE).
- **Invalid Goal**: Includes BC (not in `inspection_pairs`) → Unachievable.

