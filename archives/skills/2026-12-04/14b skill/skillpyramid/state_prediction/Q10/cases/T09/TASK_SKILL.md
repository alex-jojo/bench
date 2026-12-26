# Key-Press Queue Prediction  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing a key (K1, K2, K3) based on the color configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of the inspected color.  

## Possible Strategies  
1. Identify the target color based on the key pressed (K1: G, K2: B, K3: R).  
2. Determine the spatial configuration of the two cards of that color (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
3. Apply the configuration-specific rearrangement rule for the key.  

## Retrieved Lessons  
- **key-color-configuration-rearrangement**: General pattern for key presses, emphasizing that the same key and configuration use consistent rules.  
- **state-prediction-q10-h05**: Observed that for K3 (R) in **BOTH_RIGHT**, pressing swaps the card at position 2 with the rightmost red card (position 6).  
- **state-prediction-q10-h06**: For K3 (R) in **BOTH_RIGHT**, pressing swaps position 2 and 6.  

## Execution Checklist  
1. **Identify target color**:  
   - K3 → R (red).  
   - Current queue: `[G73, B20, G10, R56, B91, R26]`.  
   - Red cards: R56 (position 4), R26 (position 6) → **BOTH_RIGHT**.  

2. **Apply K3 rule for BOTH_RIGHT**:  
   - From **state-prediction-q10-h06**, pressing K3 swaps position 2 (B20) and position 6 (R26).  

3. **Resulting queue**:  
   - New positions:  
     - Position 2: R26 (from position 6).  
     - Position 6: B20 (from position 2).  
   - Final queue: `[G73, R26, G10, R56, B91, B20]`.  

## Cautions  
- Rearrangement rules are instance-specific and may vary across trajectories.  
- The observed rule for K3 in BOTH_RIGHT (swapping position 2 and 6) is derived from **state-prediction-q10-h06** and may not generalize to all cases.  
- If the position case changes after the press (e.g., from BOTH_RIGHT to SPLIT), this may indicate an untested edge case or a rule variation.  

Current observations and environment feedback always override this skill.