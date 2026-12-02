---
name: key-driven-color-position-rearrangement
description: |
  A high-level skill that orchestrates color-based card rearrangement based on the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key press.
---

# Key-Driven Color-Position Rearrangement  

## Purpose  
This skill abstracts the common pattern of using color-specific key presses to rearrange cards based on their initial positions, enabling consistent and goal-directed queue modifications.  

## When to Use  
When a key (K1/R, K2/B, K3/G) is pressed, and the two cards of the assigned color are in a specific positional case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

## Inputs / Expected Context  
- The current queue state with six distinct cards.  
- The color assigned to the pressed key (R, B, or G).  
- The positional case of the two cards of the assigned color (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

## Workflow  
1. **Identify Key Color**: Determine the color associated with the pressed key (K1: R, K2: B, K3: G).  
2. **Locate Cards**: Find the two cards of the assigned color in the queue.  
3. **Determine Position Case**:  
   - **BOTH_LEFT**: Both cards are in positions 1–3.  
   - **BOTH_RIGHT**: Both cards are in positions 4–6.  
   - **SPLIT**: One card is in each half.  
4. **Apply Rearrangement Rule**:  
   - **BOTH_LEFT/BOTH_RIGHT**: Move the cards to the opposite half (e.g., BOTH_LEFT → RIGHT, BOTH_RIGHT → LEFT).  
   - **SPLIT**: Swap the cards between halves or move them to the left half (as per the key's specific rule).  
5. **Execute Action**: Perform the rearrangement based on the determined rule.  

## Verification  
- Confirm that the two cards of the assigned color are rearranged according to the positional case and key color.  
- Validate that the queue state aligns with the expected goal state after the key press.  

## Constraints / Guardrails  
- The same key and positional case must use the same rearrangement rule.  
- The queue must remain consistent with the color and position-based logic.  
- The skill does not specify exact actions (e.g., swapping or moving) but abstracts the decision-making process.  

## Output  
A modified queue state where the two cards of the pressed key's color are rearranged based on their initial positions and the key's color-specific rules.
