# Track Prediction After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the exact track modification (add/remove) resulting from a button press, based on the pre-press relationship state of the button's assigned inspection pair.

## Possible Strategies
1. Identify the button's assigned inspection pair (K1: AB, K2: CD, K3: BE)
2. Determine the pre-press relationship state of the inspection pair (direct/indirect/disconnected)
3. Apply the relationship-specific rule for the button:
   - **Direct**: Remove the inspection pair's track (e.g., K2 removes CD when direct)
   - **Indirect**: Remove a track in the indirect path (e.g., K2 removes AD when CD is indirect)
   - **Disconnected**: Add a track to create an indirect connection (e.g., K2 adds BE when CD is disconnected)
4. For K1, when disconnected, add a track connecting A to another station (e.g., AC)

## Retrieved Lessons
- **button-effect-relationship-map**: Provides mapping between button presses, relationships, and track edits. Key insight: For K1 with indirect relationship, remove a track in the indirect path (e.g., AD in this case).

## Execution Checklist
1. **Analyze pre-press connectivity**: 
   - Current tracks: AC, AD, BC, BD, CD, CE, DE
   - Inspection pair AB has no direct track but is connected via A-C-B or A-D-B (indirect)
2. **Classify relationship**: Indirect (no direct AB track, but connected through other stations)
3. **Apply button-specific edit**:
   - For K1 with indirect relationship, remove a track in the indirect path (e.g., AD)
4. **Compute resulting track map**:
   - Remove AD from current tracks: AC, BC, BD, CD, CE, DE

## Cautions
- Relationship classification depends on graph connectivity analysis (e.g., indirect requires at least one path through other stations)
- Track removal targets for indirect relationships may vary contextually (e.g., AD in this case)
- Rules for K1 indirect are not explicitly defined in the rule table but inferred from pattern matching

Current observations and environment feedback always override this skill.