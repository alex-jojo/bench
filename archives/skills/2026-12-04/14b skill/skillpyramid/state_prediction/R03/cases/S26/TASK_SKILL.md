# Predict Track Toggle After Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for track maps after a single button press (K1, K2, or K3) based on the pre-press relationship (direct, indirect, disconnected) between the inspection pair's stations.

## Possible Strategies
1. Identify the inspection pair assigned to the pressed button (K1 → AB, K2 → CD, K3 → BE)
2. Classify the pre-press relationship between the pair's stations
3. Toggle the track between the pair if direct, or a connected track if indirect/disconnected
4. Maintain all other tracks unchanged

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle track based on pre-press relationship (direct → toggle direct track, indirect → toggle connected track, disconnected → toggle connecting track)
- **state-prediction-r03-h03**: K1 removes AB when direct, adds AC when disconnected
- **state-prediction-r03-h19**: K1 toggles AB (direct), AD/AC (indirect), or connecting tracks (disconnected)

## Execution Checklist
1. **Classify Relationship**:
   - Check if the inspection pair (AB) has a direct track (AB present)
   - Current tracks include AB → direct relationship

2. **Determine Toggle Action**:
   - Direct relationship → toggle the direct track (AB)
   - Current state: AB is present → remove AB

3. **Maintain Other Tracks**:
   - Keep all tracks except the toggled one (AB)
   - Resulting tracks: AC, AD, AE, BC, BD, CD

4. **Verify Consistency**:
   - Ensure the same button and relationship always select the same edit
   - Confirm the toggle aligns with the pre-press relationship classification

## Cautions
- Same button may have different effects in different states (e.g., K1 removes AB when direct but adds AC when disconnected)
- Requires accurate relationship classification before applying toggle
- Do not assume track modifications without verifying the pre-press relationship

Current observations and environment feedback always override this skill.