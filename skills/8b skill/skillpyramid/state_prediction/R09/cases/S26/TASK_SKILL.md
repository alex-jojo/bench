# Button Press Track Toggle and Connectivity Classification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing a button and classify the connectivity state of an inspection pair before the press.

## Possible Strategies
1. Identify the target track from inspection_pairs (e.g., K1 → AB).
2. Check if the target track exists in the current state (pre-press).
3. Classify connectivity pre-press: 
   - **Direct**: Track exists between the pair.
   - **Indirect**: No direct track, but stations are connected via other tracks.
   - **Disconnected**: No path exists.
4. Toggle the track (add/remove) based on its current state.

## Retrieved Lessons
- Use button assignment to determine the track toggle (e.g., K1 toggles AB).
- Classification is strictly based on pre-press state, not post-press outcomes.
- Indirect connections require alternative paths (e.g., A-B via A-D-B).

## Execution Checklist
- **Input**: Current tracks (e.g., AB, AC, AD, AE, BC, BD, CD) and button (e.g., K1).
- **Step 1**: Confirm target track (AB for K1) exists in current state. 
- **Step 2**: Classify AB as **direct** (track exists) before toggle.
- **Step 3**: Predict post-press state: AB is removed, other tracks remain unchanged.
- **Step 4**: Validate connectivity shifts (e.g., AB removal may affect paths like A-B-C-D).

## Cautions
- Ensure toggle only affects the specified track (AB for K1).
- Verify other tracks (AC, AD, AE, BC, BD, CD) remain unchanged.
- Account for indirect connections (e.g., A-E-B via AE and BE if present).

Current observations and environment feedback always override this skill.