# Key Press Rearrangement Based on Color and Card Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.

## Possible Strategies
1. **Identify Key and Color**: Determine the key (K3/R) and its assigned color (R).  
2. **Locate Cards**: Find both R cards in the current queue.  
3. **Determine Positional Case**: Check if both R cards are in the left half (positions 1–3).  
4. **Apply Rearrangement Rule**: Swap the two R cards when in BOTH_LEFT case.  
5. **Generate Next State**: Create the new queue after rearrangement.

## Retrieved Lessons
- **K3 (R)**: When both R cards are in the left half (BOTH_LEFT), swap their positions.  
- **Rule Inference**: From state-prediction-q02-h12, K3 (R) in BOTH_LEFT swaps the two R cards.  
- **Consistency**: The same key and case always use the same rule, but the exact effect depends on the current state.

## Execution Checklist
- **Current Queue**: R81 G24 R72 G91 B1 B97.  
- **Key**: K3 (R).  
- **Positional Case**: BOTH_LEFT (R cards at positions 1 and 3).  
- **Action**: Swap R cards at positions 1 and 3.  
- **Next State**: R72 G24 R81 G91 B1 B97.  

## Cautions
- The rule table is not explicitly provided, so the rearrangement logic is inferred from observed behavior.  
- The same key and case always use the same rule, but the exact effect depends on the current state.  
- Unresolved cases (e.g., BOTH_RIGHT for K3) require further testing.  

Current observations and environment feedback always override this skill.