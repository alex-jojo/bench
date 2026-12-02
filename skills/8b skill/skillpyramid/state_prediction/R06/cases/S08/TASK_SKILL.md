# Track Classification Before Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the connectivity state of the inspection pair (CD) before pressing K2, based on current track configuration and toggle logic.

## Possible Strategies
1. Verify current track presence between CD (inspection pair for K2)
2. Check if direct track exists (CD in current tracks)
3. Evaluate indirect connectivity through other stations (e.g., C-B-D)
4. Apply toggle logic to predict post-press state

## Retrieved Lessons
- **Track Toggle Rule**: K2 toggles CD track (adds if absent, removes if present)
- **Indirect Connectivity**: CD is connected via B (BC and BD tracks)
- **Classification Priorities**: Direct track overrides indirect connectivity

## Execution Checklist
- **Current Tracks**: AB, AC, BC, BD, CE, DE
- **Direct Check**: CD not in current tracks → No direct connection
- **Indirect Path**: C-B-D exists (BC and BD tracks) → Indirect connection
- **Toggle Effect**: Pressing K2 adds CD track

## Cautions
- Assumes consistent toggle behavior for K2
- Confirms indirect path exists through BC and BD tracks
- Classification is based on pre-press state only

Current observations and environment feedback always override this skill.