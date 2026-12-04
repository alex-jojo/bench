# Predict Track Toggle for K2 (CD Pair)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single K2 button press, which toggles the CD track based on the pre-press relationship state between C and D.

## Possible Strategies
1. Classify the pre-press relationship between C and D as direct, indirect, or disconnected
2. Toggle the CD track based on the classification:
   - Direct → Remove CD track
   - Indirect/Disconnected → Add CD track
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r12-h03: K2 toggles CD track based on pre-press relationship state
- From state-prediction-r12-h12: CD toggle logic depends on relationship classification
- From state-prediction-r12-h07: K2 removes CD if direct, adds if indirect/disconnected

## Execution Checklist
1. Analyze current tracks: AC, AE, BC, BD, BE, CE, DE
2. Determine C-D relationship:
   - No direct CD track
   - C connected to B (BC) and D connected to B (BD) → Indirect connection via B
   - C connected to E (CE) and D connected to E (DE) → Indirect connection via E
3. Since relationship is indirect, K2 adds CD track
4. Final track map includes all original tracks plus CD

## Cautions
- Same button may have different effects in different initial states
- Must verify CD track presence before toggling
- Relationship classification depends on existence of alternative routes

Current observations and environment feedback always override this skill.