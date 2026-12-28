# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB pair) based on the pre-press relationship and the rule that the same button and relationship always select the same edit.

## Possible Strategies
1. Determine the pre-press relationship of AB (direct, indirect, or disconnected).
2. Apply the edit for K1 based on the relationship (add or remove the inspection pair track).
3. Generate the post-press track map by applying the edit.

## Retrieved Lessons
- **K1 (AB):** If the relationship is direct, the edit is to remove AB. If indirect, the edit is to add AB. If disconnected, the edit is to add AB.
- **Rule consistency:** The same button and relationship always select the same edit, but the trajectory may show conflicting actions (e.g., removing unrelated tracks).

## Execution Checklist
- **Step 1:** Check if AB is present in the initial tracks. If yes, the relationship is direct.
- **Step 2:** Apply the edit for K1: remove AB (direct relationship).
- **Step 3:** Generate the post-press track map by removing AB from the initial list.

## Cautions
- The same button may have different effects based on the map state.
- The edit may target a track unrelated to the inspection pair (e.g., removing AE instead of AB).
- Current observations and environment feedback always override this skill.

Current observations and environment feedback always override this skill.