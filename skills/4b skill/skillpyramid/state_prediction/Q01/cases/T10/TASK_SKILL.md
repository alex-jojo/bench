# Key-Color Rearrangement Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define consistent rules for key presses based on the inspected color and the positions of the two cards of that color, ensuring predictable and reusable behavior across trajectories.

## Possible Strategies
1. **Identify the inspected color** for the key (K1: R, K2: B, K3: G).  
2. **Determine the case** (BOTH_LEFT, BOTH_RIGHT, or SPLIT) based on the positions of the two cards of the inspected color.  
3. **Apply the rearrangement rule** (swap or move) as per the key and case.  

## Retrieved Lessons
- **K2 (Blue)** with **BOTH_RIGHT** case: Swap the two blue cards.  
- **Case determination**: Both blue cards must be in positions 4–6.  
- **Verification**: Confirm the queue reflects the expected rearrangement after the key press.  

## Execution Checklist
1. **Check the current queue** for the positions of the two blue cards (B93 and B91).  
2. **Confirm the case**: Both blue cards are in positions 4–6 (positions 5 and 6).  
3. **Apply the rule**: Swap the two blue cards (B93 and B91) in the queue.  
4. **Validate the result**: The queue becomes [R67, G63, G90, R46, B91, B93].  

## Cautions
- The same key and case always use the same rearrangement rule.  
- A press that leaves the queue unchanged still costs one action.  
- This skill assumes the inspected color and case are correctly identified.  

Current observations and environment feedback always override this skill.