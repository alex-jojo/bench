# Predict Track Map After Pressing K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K2 (CD) by analyzing the pre-press relationship of the inspection pair and applying the button's edit rule.

## Possible Strategies
1. Determine the pre-press relationship of the inspection pair (CD) as either direct, indirect, or disconnected.
2. Apply the button's edit (add/remove track) based on the relationship.
3. Update the track map accordingly.

## Retrieved Lessons
- **state-prediction-r09-h02**: Button K2 removes CD when direct, adds BD when CD is absent.
- **state-prediction-r09-h10**: Button effects depend on the current state, not strictly on the pre-press relationship.
- **state-prediction-r09-h17**: For K3 (BE), the edit depends on the pre-press relationship (disconnected → add BE).

## Execution Checklist
1. **Identify pre-press relationship for CD**:
   - Check if CD is directly connected (present in tracks).
   - If not, check for indirect connections (e.g., via B or E).
   - In the initial state, CD is not present, but C and D are connected via B (BC-BD) and E (CE-DE). Thus, the relationship is **indirect**.
2. **Apply K2's edit**:
   - If the relationship is **indirect**, the button's edit is to **add CD** (to make it direct).
   - If the relationship is **disconnected**, the button's edit is to **add BD** (as observed in step 2 of the trajectory).

## Cautions
- Button effects may depend on the current state, not strictly on the pre-press relationship.
- Verify connectivity before applying edits to avoid unintended changes.
- The same button and relationship always select the same edit, but the edit may target any track on the map.

Current observations and environment feedback always override this skill.