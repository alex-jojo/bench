# Predict Track Map After Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1, classify the station pair AB before the press, and determine the resulting connectivity.

## Possible Strategies
1. Check the current track status of the assigned pair (AB) before the press.
2. Apply the toggle effect (add/remove) based on the pair's current state.
3. Determine the resulting connectivity classification (direct/indirect/disconnected) after the toggle.

## Retrieved Lessons
- **Toggle Mechanism**: Pressing a button (e.g., K1: AB) toggles the presence of the track between the pair's stations. If the track is present, it is removed; if absent, it is added (state-prediction-r09-h12).
- **Track State Analysis**: Before pressing K1, the pair AB has a direct track (AB is present in the initial observation), so it is classified as "direct" (state-prediction-r09-h08).

## Execution Checklist
1. **Check Current Track Status**: 
   - The initial tracks include AB (present). 
   - Classify AB as "direct" because a direct track exists.
2. **Apply Toggle Effect**: 
   - Pressing K1 toggles the track between A and B. Since AB is present, it is removed.
3. **Predict Resulting Track Map**: 
   - Remove AB from the initial tracks. The new tracks are AC, AD, AE, BC, BD, BE, CD.

## Cautions
- The same button (K1) always applies the same edit (toggle the track between AB). 
- State-dependent effects may vary, but the toggle is applied strictly to the pair's stations. 
- Current observations override any conflicting rules from retrieved skills.

Current observations and environment feedback always override this skill.