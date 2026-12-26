# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify the relationship between stations in an inspection pair (direct, indirect, disconnected) before a button press, based on the current track map and toggle rules.

## Possible Strategies
1. Verify existence of direct track between inspection pair (CD in this case)
2. Check for indirect connections through other stations when direct track is absent
3. Apply K2's track toggle effect to predict post-press state

## Retrieved Lessons
- The inspection pair CD is assigned to K2, which toggles the CD track.
- The current track map includes BC, BD, and other connections that create indirect paths between C and D.

## Execution Checklist
- Confirm CD track is absent from current tracks (verified: not in [AB, AD, AE, BC, BD, BE, CE, DE])
- Check for indirect connections: 
  - C connected to B (BC)
  - B connected to D (BD)
  - This creates an indirect path between C and D through B
- Classify as "indirect" since no direct track exists but indirect path is present

## Cautions
- Assumes K2 consistently toggles CD track
- Requires accurate initial track state observation
- Does not account for potential changes in other tracks during the toggle operation

Current observations and environment feedback always override this skill.