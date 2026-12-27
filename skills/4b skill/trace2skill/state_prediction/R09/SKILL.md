# Complete skill directory

## File SKILL.md

---
name: r09-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

1. Verify track presence and pre-press relationship (direct/indirect/disconnected) for the inspection pair's track.
2. For each inspection pair:
   - K1 (AB): If track is missing, add AB to complete the goal state. If present, remove it.
   - K2 (CD): If track is present, remove it. If absent, add it.
   - K3 (BE): Toggle track presence based on current state. Check BE existence before applying edits.
3. Focus on tracks part of the goal state. Avoid redundant modifications to unrelated tracks.
4. For disconnected pairs: Always add the inspection pair track.
5. For direct pairs: Remove the existing track between the pair.
6. For indirect pairs: No edit needed (track remains).

### Relationship Verification
- Direct: Track exists between stations
- Indirect: Track doesn't exist but stations are connected via other tracks
- Disconnected: No path exists between stations

### Key-Specific Targeting
- Always edit the track directly specified by the inspection pair (e.g., AB for K1, CD for K2, BE for K3)
- Do not modify tracks unrelated to the inspection pair

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Detailed examples of track modification rules
---

## Track Presence Check
- If track AB is not in state [BC, BE], do not remove it.
- Always add a track if it's missing and the key's inspection pair requires it.

## Key-Specific Targeting
- K3 (BE) must modify BE, not BD.
- K2 (CD) must only affect CD if present.

## Goal State Preservation
- BE must remain in the state if it's part of the goal.
- Remove only tracks that are not required for the goal.

