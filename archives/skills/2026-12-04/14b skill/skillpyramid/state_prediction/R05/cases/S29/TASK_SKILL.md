# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration changes after a single button press based on inspection pair relationships (direct/indirect/disconnected)

## Possible Strategies
1. Classify initial relationship between inspection pair stations
2. Apply toggle logic based on relationship state:
   - Direct → Remove track
   - Indirect/Disconnected → Add direct track (or connecting track if disconnected)
3. Update track list with the change while preserving all other tracks

## Retrieved Lessons
- Button press effects depend on initial station relationship state (direct/indirect/disconnected)
- For indirect relationships, button press typically adds the direct track between the pair (as seen in H01 step 5 where K1 added AB when A-B were connected via C)
- Edge cases exist where unrelated tracks might be modified (e.g., K1 adding DE in H20 step 6), but these require specific state conditions

## Execution Checklist
1. Identify inspection pair for K1: AB
2. Analyze current tracks: AC, AD, BC, BD, DE
3. Determine A-B relationship:
   - No direct AB track
   - Connected via C (A-C-B) and D (A-D-B)
   - Classify as **indirect**
4. Apply toggle logic for indirect relationship:
   - Add direct track AB
5. Update track list to include AB while keeping all other tracks

## Cautions
- Same button may have different effects in different initial states
- Verify connectivity classification first before applying toggle logic
- Unresolved edge cases may involve modifying unrelated tracks under specific conditions

Current observations and environment feedback always override this skill.