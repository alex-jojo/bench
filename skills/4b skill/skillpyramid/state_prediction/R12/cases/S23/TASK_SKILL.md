# Predict Track Map After Pressing K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 (AB) based on the pre-press relationship of the inspection pair and button-edit rules.

## Possible Strategies
1. Classify the pre-press relationship of AB (direct/indirect/disconnected).
2. Apply K1's edit rule based on the relationship (remove AB if direct).
3. Update the track map by removing AB if the relationship is direct.

## Retrieved Lessons
- **K1 (AB)**: When the relationship is **direct**, remove the track AB (state-prediction-r12-h10, state-prediction-r12-h08).
- **Pre-press relationship check**: AB is directly connected (track exists) → relationship is **direct** (state-prediction-r12-h16).
- **Track modification logic**: Edits must target tracks directly or indirectly connecting the inspection pair (state-prediction-r12-h01).

## Execution Checklist
1. **Classify AB's relationship**: AB is present → **direct**.
2. **Apply K1's edit**: Remove AB (direct → remove).
3. **Update track map**: Exclude AB from the current tracks.

## Cautions
- Assumes K1's edit follows the pre-press relationship rule; environment feedback may override rules.
- No other tracks are modified unless explicitly required by the relationship (e.g., K3's edits for BE).
- Current observations always take precedence over rules.

Current observations and environment feedback always override this skill.