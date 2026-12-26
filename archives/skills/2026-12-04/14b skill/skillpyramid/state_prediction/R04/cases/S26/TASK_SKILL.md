# Track Toggle Inspection Pair

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track toggle operations when pressing K1, K2, or K3 buttons. The inspection pair for K1 is AB.

## Possible Strategies
1. Evaluate the pre-press relationship between the inspection pair stations (AB for K1)
2. Apply toggle operation based on relationship classification:
   - Direct (track exists): Remove the track
   - Indirect/Disconnected (no direct track): Add the track
3. Maintain all other tracks unchanged
4. Check for trajectory-specific secondary modifications if applicable

## Retrieved Lessons
- Core toggle logic from `track-toggle-inspection-pair` skill: Toggle the track between inspection pair based on pre-press relationship state
- From `state-prediction-r04-h03`: No secondary modifications needed for K1 in this scenario (AB was directly connected)
- From `state-prediction-r04-h06`: K1 adds CE only if A and B are directly connected, but this is an exception not handled by core toggle logic

## Execution Checklist
1. Confirm inspection pair for K1 is AB
2. Check current track status between A and B:
   - Current tracks include AB → direct connection
3. Apply toggle operation:
   - Remove AB track
4. Maintain all other tracks (AC, AD, AE, BC, BD, CD) unchanged
5. Verify final track configuration excludes AB

## Cautions
- Button effects depend on initial state; same button may add/remove tracks differently based on pre-existing connections
- Secondary modifications (like adding CE) are not part of core toggle logic and require specific conditions
- Always verify against current observation and environment feedback

Current observations and environment feedback always override this skill.