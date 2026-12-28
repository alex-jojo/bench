# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB inspection pair) by determining if AB is direct, indirect, or disconnected before the press and applying the corresponding edit.

## Possible Strategies
1. Check if AB exists in the current track map (pre-press state).
2. Classify AB's relationship (direct/indirect/disconnected).
3. Apply the rule: if direct, remove AB; if disconnected, add AB.
4. Update the track map accordingly.

## Retrieved Lessons
- **state-prediction-r08-h20**: Rules for direct/indirect/disconnected relationships (remove AB if direct).
- **state-prediction-r08-h06**: Use relationship-analyzer to evaluate inspection pair AB.

## Execution Checklist
- **Check pre-press tracks**: AB is present (direct relationship).
- **Apply edit**: Remove AB track.
- **Update track map**: Exclude AB from the final list.

## Cautions
- The same button (K1) and relationship (AB) always trigger the same edit (remove AB if direct).
- Ensure no other tracks are modified unless explicitly required by inspection pair rules.
- Current observations override any pre-defined logic.

Current observations and environment feedback always override this skill.