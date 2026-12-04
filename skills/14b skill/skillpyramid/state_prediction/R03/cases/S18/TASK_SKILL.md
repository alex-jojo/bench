# Predict Track Toggle After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track configuration after a single button press (K1, K2, or K3) based on the pre-press relationship (direct/indirect/disconnected) between the inspection pair's stations.

## Possible Strategies
1. **Classify the pre-press relationship** between the inspection pair's stations (direct, indirect, disconnected).
2. **Toggle the appropriate track** based on the relationship:
   - *Direct*: Toggle the direct track between the pair (e.g., AB for K1).
   - *Indirect/Disconnected*: Toggle a connected track (e.g., BE for K1 when indirect).
3. **Preserve all other tracks** not involved in the toggle.

## Retrieved Lessons
- **button-toggle-state-dependent-track**: Toggle a track connected to the inspection pair based on pre-press relationship (direct, indirect, disconnected).
- **state-prediction-r03-h03**: Pressing K1 removes BE when A-B are indirectly connected, adds AC when A-B are disconnected.

## Execution Checklist
1. **Classify pre-press relationship** for the inspection pair (AB for K1):
   - *Direct*: AB is present.
   - *Indirect*: A-B connected via other stations (e.g., A-E-B).
   - *Disconnected*: No path between A and B.
2. **Apply toggle**:
   - *Direct*: Toggle AB (remove if present, add if absent).
   - *Indirect*: Toggle a connected track (e.g., BE, AD, BC).
   - *Disconnected*: Toggle a direct track (e.g., AB) or a connecting track (e.g., AC).
3. **Maintain all other tracks** not involved in the toggle.

## Cautions
- Same button may have different effects in different states (e.g., K1 removes BE when indirect, adds AC when disconnected).
- The toggle depends strictly on the pre-press relationship and inspection pair.
- Do not assume track modifications without verifying the pre-press relationship.

Current observations and environment feedback always override this skill.