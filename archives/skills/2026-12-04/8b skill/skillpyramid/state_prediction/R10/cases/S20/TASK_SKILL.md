# Track Toggle Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify station pairs as direct (track exists), indirect (no direct track but connected via others), or disconnected (no route) before a button press, based on the toggle operation's effect.

## Possible Strategies
1. Verify current track presence for the inspection pair (CD for K2)
2. Check if the track exists in the current map state
3. Evaluate indirect connectivity through other stations if no direct track exists
4. Classify based on presence of direct track or indirect routes

## Retrieved Lessons
- The inspection pair CD (K2) is not present in the current tracks
- Stations C and D are connected through multiple indirect routes (e.g., C-A-D, C-B-D, C-E-D)
- Button press K2 will add CD track, but classification occurs before the press

## Execution Checklist
- Confirm CD track is absent from current tracks [AB, AC, AD, AE, BC, BD, CE, DE]
- Verify indirect connectivity exists through shared connections (A, B, E)
- Classify as indirect since no direct track exists but indirect routes are present

## Cautions
- Assumes track toggles only affect specified pair (CD)
- Does not account for cascading connectivity changes from other track modifications
- Requires explicit verification of indirect routes in the current map state

Current observations and environment feedback always override this skill.