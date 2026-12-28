# Key-Color Rearrangement Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define consistent rules for key presses based on the inspected color and the positions of the two cards of that color, ensuring predictable and reusable behavior across trajectories.

## Possible Strategies
1. Identify the two Blue cards in the queue.  
2. Determine their positions: one in the left half (positions 1–3), one in the right half (positions 4–6).  
3. Apply the SPLIT case rule for K2 (Blue): swap the two Blue cards.  

## Retrieved Lessons
- **Key-color-rearrangement-rules**: Defines that for K2 (Blue) in SPLIT case, the two Blue cards are swapped.  

## Execution Checklist
- **Locate Blue cards**: Identify positions of B48 (position 3) and B45 (position 6).  
- **Confirm SPLIT case**: One Blue card in left half, one in right half.  
- **Execute swap**: Exchange B48 and B45.  

## Cautions
- Actions must align with the inspected color (Blue) and case (SPLIT).  
- The same key and case always use the same rule (swap for K2 in SPLIT).  
- The queue remains unchanged if no action is needed, but this press requires a swap.  

Current observations and environment feedback always override this skill.