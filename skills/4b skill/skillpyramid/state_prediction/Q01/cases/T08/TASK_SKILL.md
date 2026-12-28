# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with blue inspection and BOTH_LEFT case by applying color-based rearrangement rules.

## Possible Strategies
1. Identify the inspected color (B) and case (BOTH_LEFT).  
2. Locate both blue cards in positions 1-3.  
3. Execute swap operation to exchange their positions.  

## Retrieved Lessons
- **key-color-rearrangement-rules**: Uses color inspection and position cases to determine swap/move operations. For K2 (Blue) with BOTH_LEFT, the rule specifies swapping the two blue cards.

## Execution Checklist
- **Confirm inspection color is B**: The current queue has two blue cards (B76, B63).  
- **Verify both B cards are in left half**: Both blue cards are in positions 1 and 2 (positions 1–3).  
- **Apply swap**: Exchange the two blue cards in positions 1 and 2.  

## Cautions
- Action space is empty: This skill defines logical steps, not executable commands.  
- The same key and branch always use the same rule (swap for K2 with BOTH_LEFT).  
- Actions that leave the queue unchanged still count as one action.  

Current observations and environment feedback always override this skill.