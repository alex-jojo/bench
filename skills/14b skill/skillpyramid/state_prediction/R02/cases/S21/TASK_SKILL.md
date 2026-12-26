# Track Edit Predictor for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB inspection pair) by applying relationship-based edit rules while preserving all other tracks.

## Possible Strategies
1. Classify AB relationship as direct/indirect/disconnected
2. Apply K1-specific edit rules based on relationship classification
3. Maintain all tracks except the edited one

## Retrieved Lessons
- From state-prediction-r02-h12: When AB is indirectly connected, K1 adds direct AB track
- From state-prediction-r02-h13: K1 button has relationship-dependent edits (e.g., removes CE when AB disconnected)
- From state-prediction-r02-h20: K1 has exception - when AB is direct, it adds CD instead of toggling AB

## Execution Checklist
1. Confirm current tracks include AB (direct connection exists)
2. Classify AB relationship as "direct" since AB is present
3. Apply K1 rule for direct AB relationship: add CD track
4. Maintain all other tracks (AC, AD, AE, BD, BE, CE, DE)
5. Verify no other tracks are modified

## Cautions
- Assumes relationship-to-edit mapping from retrieved skills may not be universally applicable
- No explicit rule table provided - relying on observed patterns from trajectories
- May fail if initial state classification differs from skill assumptions (e.g., if AB was actually indirectly connected despite being present)

Current observations and environment feedback always override this skill.