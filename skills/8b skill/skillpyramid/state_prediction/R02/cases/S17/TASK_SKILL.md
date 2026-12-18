# Button Press Track Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button by analyzing pre-press connectivity of its inspection pair and applying the toggle operation.

## Possible Strategies
1. Identify the inspection pair for the button (K1: AB)
2. Check pre-press connectivity of the pair using current tracks
3. Apply toggle operation (add/remove track based on presence)
4. Maintain all other tracks unchanged

## Retrieved Lessons
- **K1 (AB)** toggles the AB track based on pre-press presence
- Pre-press relationship classification follows:
  - Direct: Track exists
  - Indirect: Track absent but alternate route exists
  - Disconnected: Track absent and no alternate route
- The same button always performs the same edit (add/remove inspection pair track)

## Execution Checklist
- **Current Tracks:** AB, AC, AD, AE, BC, BD, BE, CE
- **Button Press:** K1 (AB)
- **Pre-Press Check:** AB track exists → Direct relationship
- **Edit Operation:** Remove AB track (toggle operation)
- **Post-Press Tracks:** AC, AD, AE, BC, BD, BE, CE

## Cautions
- Assumes toggle operation unless proven otherwise
- Verifies pre-press connectivity state before applying edits
- No unintended edits to non-inspection pair tracks

Current observations and environment feedback always override this skill.