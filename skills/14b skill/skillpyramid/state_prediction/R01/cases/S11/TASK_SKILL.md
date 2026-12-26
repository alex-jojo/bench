# Track Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after one button press based on the inspection pair's pre-press relationship state (direct, indirect, disconnected).

## Possible Strategies
1. Identify the inspection pair based on the pressed button (K1: AB, K2: CD, K3: BE)
2. Classify the pre-press relationship between the inspection pair
3. Apply the toggle rule based on the button and relationship state:
   - Direct: Remove the direct track between the pair
   - Disconnected: Add the direct track between the pair
   - Indirect: Modify an auxiliary track based on predefined patterns

## Retrieved Lessons
- **state-prediction-r01-h19**: Toggle pattern for CD relationship state (remove/add direct track for direct/disconnected, modify auxiliary tracks for indirect)
- **state-prediction-r01-h01**: K1 (AB) removes direct AB track when present; indirect cases show variable edits (e.g., removing AD or DE)
- **state-prediction-r01-h07**: For K1 (AB) with indirect relationship, the indirect-path-modification skill may remove an auxiliary track (e.g., AE, AD, or AC)

## Execution Checklist
1. **Identify Inspection Pair**: K1 corresponds to AB
2. **Classify Relationship**:
   - Direct: Track AB exists
   - Indirect: No direct AB track, but A and B are connected via other stations
   - Disconnected: No route exists between A and B
3. **Apply Edit**:
   - **Direct**: Remove AB track
   - **Disconnected**: Add AB track
   - **Indirect**: 
     - Use indirect-path-modification skill to modify an auxiliary track (e.g., remove AD or AC)
     - Historical patterns suggest removing a track that connects A or B to a common station (e.g., C or D)

## Cautions
- Relationship classification depends on the current track state; same action may have different effects in different states
- Indirect relationship edits are less predictable and may vary based on auxiliary track selection
- No explicit rule table is provided, so edits must follow patterns observed in retrieved skills

Current observations and environment feedback always override this skill.