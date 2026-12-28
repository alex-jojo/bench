# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, considering the pre-press relationship of the AB pair and applying the corresponding edit (add/remove track).

## Possible Strategies
1. Determine the pre-press relationship of AB (direct, indirect, or disconnected).
2. Apply the action (add/remove track) based on the inspection pair's rules.
3. Generate the post-press track map.

## Retrieved Lessons
- **K1 (AB) Relationship**: The pair AB is **indirect** before the press because there is no direct track between A and B, but they are connected via C and D (tracks AC, AD, BC, BD).
- **Action for Indirect Relationship**: When the inspection pair is indirect, the action is to **add a track** between the pair (AB) to make it direct.
- **Consistent Edit Rule**: The same button and relationship always select the same edit. For K1 (AB) with an indirect relationship, the edit is to **add AB**.

## Execution Checklist
- **Check Pre-Press State**: The initial tracks are AC, AD, BC, BD, DE. No direct track exists between A and B, but they are connected via C and D → **indirect** relationship.
- **Apply Action**: Add the track AB to connect A and B directly.
- **Generate Post-Press Map**: The tracks after pressing K1 will include AB, AC, AD, BC, BD, DE.

## Cautions
- Ensure the action aligns with the inspection pair's relationship and the current track state.
- Avoid contradictions between pre-press and post-press states.
- The same button and relationship always select the same edit, so the action for K1 (AB) with an indirect relationship is to add AB.