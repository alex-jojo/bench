# Key-Driven Color-Position Rearrangement 

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT positional case for green cards.

## Possible Strategies
1. Identify the color associated with K3 (G).  
2. Locate both G cards in the current queue.  
3. Apply the SPLIT rearrangement rule: move both G cards to the left half (positions 1–3).  
4. Predict the resulting queue state.  

## Retrieved Lessons
- **SPLIT case**: Move both cards to the left half (positions 1–3).  
- **Color-specific movement**: G cards are rearranged based on their initial positions.  
- **Consistency**: The same key and case use the same rearrangement rule.  

## Execution Checklist
- **Current queue**: R35, R41, G91, G95, B45, B89.  
- **Color**: G (K3).  
- **Position case**: SPLIT (G91 in position 3, G95 in position 4).  
- **Action**: Move both G cards to the left half.  
- **Resulting queue**: R35, G91, G95, R41, B45, B89.  

## Cautions
- Rearrangement effects depend on current queue state.  
- Exact movement rules are environment-specific and not fully specified in provided context.  
- Verify that the predicted queue matches observed patterns from similar cases.  

Current observations and environment feedback always override this skill.