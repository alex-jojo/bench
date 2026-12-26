# Track Prediction After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after button presses, specifically for K2 (CD pair) based on pre-press relationship classification.

## Possible Strategies
1. Analyze current tracks to determine if CD is direct, indirect, or disconnected
2. Apply rule-based edits based on the relationship classification:
   - If indirect (connected via other stations), remove DE (per H19 step 5 and H13 examples)
   - If direct (CD track exists), remove CD (per H19 step 1)
   - If disconnected (no path between C and D), add BC (per H19 step 3)

## Retrieved Lessons
- From state-prediction-r10-h19: Confirmed that when CD is indirect (connected via B or E), pressing K2 removes DE (as seen in step 5)
- From state-prediction-r10-h13: Confirmed that when CD is indirectly connected (via E), pressing K2 removes DE (step 1 example)
- From state-prediction-r10-h01: Observed that K2 actions often target tracks connected to the inspection pair's stations (C/D)

## Execution Checklist
1. Check current tracks: AB, AC, BC, BD, CE, DE
2. Determine CD relationship:
   - No direct CD track
   - Indirect connection via B (C-B-D) and via E (C-E-D)
3. Apply rule for K2 (CD) with indirect relationship:
   - Remove track DE
4. Maintain all other tracks unchanged

## Cautions
- Relationship classification must be accurate (direct/indirect/disconnected)
- Assumes consistent rule application for K2-CD pairs across states
- May require additional rules if multiple indirect paths exist (e.g., via B and via E)

Current observations and environment feedback always override this skill.