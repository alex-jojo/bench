# Predict Queue After K2 Press  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Predict the queue state after pressing K2 in instance Q08, where color R cards are in a SPLIT configuration (one in positions 1–3, one in 4–6).  

## Possible Strategies  
1. Identify the two R cards in the current queue.  
2. Confirm they are in a SPLIT configuration (positions 2 and 4 in the given example).  
3. Apply the predefined rule for K2 (R) in SPLIT case: swap positions 3 and 5.  
4. Derive the new queue state based on the swap.  

## Retrieved Lessons  
- **color-position-inspection-and-action**: Provides atomic logic for identifying color pairs and their spatial configurations (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- **state-prediction-q08-h05**: Defines instance-specific rules for K2 (R) in SPLIT case as swapping positions 3 and 5.  
- **state-prediction-q08-h16**: Emphasizes consistency in rule application for the same key/configuration pair.  

## Execution Checklist  
1. **Identify R cards**: Locate both R cards in the queue (e.g., R62 at position 2 and R65 at position 4).  
2. **Verify SPLIT case**: Confirm one R is in positions 1–3 and the other in 4–6.  
3. **Apply K2 SPLIT rule**: Swap the cards at positions 3 and 5 (e.g., G85 and B31).  
4. **Derive new queue**: Update the queue state with the swapped positions.  

## Cautions  
- Ensure the rule for K2/SPLIT (swap positions 3 and 5) is applied consistently across all states.  
- Avoid assuming untested configurations (e.g., K2 with BOTH_LEFT or BOTH_RIGHT).  
- Validate position indices (1–6) strictly based on the current queue.  

Current observations and environment feedback always override this skill.