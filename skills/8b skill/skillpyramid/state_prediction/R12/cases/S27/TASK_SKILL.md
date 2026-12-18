# Track Map Prediction for K1 Button Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the track map after pressing K1 and classify the pre-press relationship of the AB inspection pair.

## Possible Strategies
1. Confirm K1's inspection pair (AB) and pre-press relationship status
2. Determine if AB track exists in current map
3. Apply button's toggle operation to AB track
4. Predict resulting connectivity state for AB pair

## Retrieved Lessons
- **K1 (AB)** toggles the AB track (state-prediction-r12-h12). 
- **Direct relationship** means a direct track exists between the stations (state-prediction-r12-h02). 
- **Indirect relationship** requires connectivity through other stations (state-prediction-r12-h09). 

## Execution Checklist
- **Pre-Press Check**: Verify AB track exists in current tracks: `AB, AC, AD, AE, BC, BD, BE, CD` → AB is present. 
- **Relationship Classification**: AB has a direct track (exists) → **direct**. 
- **Edit Operation**: Pressing K1 toggles AB → **remove AB**. 
- **Post-Press Tracks**: All current tracks except AB: `AC, AD, AE, BC, BD, BE, CD`. 
- **Post-Press Connectivity**: A and B remain connected via AC/BC, AD/BD, AE/BE → **indirect** (but classification is pre-press). 

## Cautions
- Assumes consistent button behavior; verify pre-press track existence. 
- Post-press connectivity may change, but classification is based on pre-press state. 

Current observations and environment feedback always override this skill.