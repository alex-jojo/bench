# Color-Position Branching Key Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A generalized pattern for handling key presses (K1-G, K2-B, K3-R) by determining card rearrangements based on color-specific positional branching (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. **Identify the key and color**: K1 corresponds to color G.  
2. **Assess positional branch**: Both G cards (G40 at position 1, G43 at position 3) are in the left half (positions 1–3), so case is BOTH_LEFT.  
3. **Apply color-specific rule**: For K1 (G) in BOTH_LEFT, move the two G cards to the front (positions 1 and 2).  
4. **Execute action**: Rearrange the queue to place G40 and G43 in positions 1 and 2, shifting other cards rightward.

## Retrieved Lessons
- **K1 (G) in BOTH_LEFT**: Move both G cards to the front (positions 1 and 2) as per state-prediction-q10-h05.  
- **Positional case logic**: Both cards in left half → apply BOTH_LEFT rule (color-position-branching-key-rearrangement).  
- **Consistent rule application**: Same key/case pair always uses the same rearrangement (state-prediction-q10-h18).

## Execution Checklist
- **Locate G cards**: Confirm positions 1 (G40) and 3 (G43).  
- **Determine case**: Both in left half → BOTH_LEFT.  
- **Apply rule**: Move G40 to position 1 (already there), G43 to position 2, and shift R24 to position 3.  
- **Generate next_state**: [G40, G43, R24, R19, B17, B70].  

## Cautions
- Assumes consistent rule application for same key/case pairs.  
- Overrides if environment feedback contradicts expected rearrangement.  
- Unresolved cases (e.g., K1 in BOTH_LEFT) rely on trajectory-derived rules.  

Current observations and environment feedback always override this skill.