# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the inspection pair's connectivity state (direct/indirect/disconnected) based on the pre-press state.

## Possible Strategies
1. **Identify the track to toggle** using `inspection_pairs` (e.g., K1 → AB).
2. **Check pre-press track existence** for the pair (e.g., AB is already present).
3. **Classify connectivity** using existing tracks before toggling:
   - **Direct**: Track exists between the pair (e.g., AB is present).
   - **Indirect**: No direct track, but stations are connected via other tracks (e.g., A-B via A-C-B).
   - **Disconnected**: No path exists between stations.

## Retrieved Lessons
- **Track Toggling**: Pressing K1 removes AB since it is already present.
- **Connectivity Classification**: Pre-press state determines classification, not post-press outcomes.
- **Indirect Paths**: Alternative routes (e.g., A-B via A-C-B) do not change direct connection status if the track exists.

## Execution Checklist
- **Verify current tracks** include AB (yes, per `before` observation).
- **Classify AB** as **direct** because the track exists pre-press.
- **Predict post-press state**: AB is removed, but other tracks (AC, AD, AE, BC, BD, BE, CE) remain unchanged.

## Cautions
- **Do not assume** post-press connectivity for classification.
- **Ensure all tracks** except the toggled pair remain unchanged.
- **Double-check alternative paths** only if the direct track is absent.

Current observations and environment feedback always override this skill.