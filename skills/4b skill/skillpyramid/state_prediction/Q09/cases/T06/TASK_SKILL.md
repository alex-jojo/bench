# Key-Driven Color-Position Rearrangement 

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K3 with color G and position case BOTH_RIGHT.

## Possible Strategies
1. Identify the color (G) and position case (BOTH_RIGHT) for K3.  
2. Locate the two G cards in the queue.  
3. Apply the rule for BOTH_RIGHT: move both G cards to the left half (positions 1–3).  
4. Generate the predicted queue state after the rearrangement.  

## Retrieved Lessons
- **key-driven-color-position-rearrangement**: Color-based rearrangement logic (BOTH_RIGHT → left).  
- **state-prediction-q09-h09**: Position-case prioritization (BOTH_RIGHT → left).  
- **state-prediction-q09-h07**: Color-position interaction (G cards in right → left).  

## Execution Checklist
- **Current queue**: R15 R56 B33 B96 G81 G70.  
- **Color**: G (K3).  
- **Position case**: BOTH_RIGHT (G81 at 5, G70 at 6).  
- **Action**: Move both G cards to the left half (positions 1–3).  

## Cautions
- Position case must match actual card positions.  
- Color inspection must align with key assignment.  
- Queue state updates are irreversible.  

Current observations and environment feedback always override this skill.