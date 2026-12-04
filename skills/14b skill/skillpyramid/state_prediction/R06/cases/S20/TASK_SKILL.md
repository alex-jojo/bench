# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track configuration after a single button press (K2) based on initial state and inspection pair mapping.

## Possible Strategies
1. Identify the inspection pair from the button action (K2 → CD)
2. Check initial connection status between C and D (indirect via A/B)
3. Apply toggle: add CD track (since it's absent in initial state)
4. Preserve all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r06-h18: Buttons toggle the inspection pair's track (K2 toggles CD)
- From state-prediction-r06-h04: K2 removes tracks connected to C when present (but CD is absent here)
- From state-prediction-r06-h02: K2 adds CD when needed to progress toward goal

## Execution Checklist
1. Confirm inspection pair for K2 is CD
2. Verify CD track is absent in initial state ([AB, AC, AD, AE, BC, BD, CE, DE])
3. Add CD track to the configuration
4. Ensure no other tracks are modified (preserve AB, AC, AD, AE, BC, BD, CE, DE)

## Cautions
- Button effect depends on initial relationship state (direct/indirect/disconnected)
- Some trajectories show K2 affecting other tracks (BC, DE), but this skill assumes CD toggle
- Same button may have different effects in different contexts, but this instance assumes consistent toggle

Current observations and environment feedback always override this skill.