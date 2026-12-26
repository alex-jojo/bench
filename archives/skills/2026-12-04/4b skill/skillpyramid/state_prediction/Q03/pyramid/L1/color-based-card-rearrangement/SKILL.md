---
name: color-based-card-rearrangement
description: |
  Abstract skill for color-driven card rearrangement based on key presses and positional rules
---

# Color-Based Card Rearrangement  

## Purpose  
A high-level framework for rearranging cards based on color assignments and positional rules when keys are pressed.  

## When to Use  
- When a key (K1/G, K2/R, K3/B) is pressed.  
- When the queue contains two cards of the key's color.  
- When the cards are in positions that trigger a split (SPLIT), both-left (BOTH_LEFT), or both-right (BOTH_RIGHT) rule.  

## Inputs / Expected Context  
- A queue of six distinct cards.  
- The color assigned to the pressed key (G, R, or B).  
- The positions of the two cards of the key's color in the queue.  

## Workflow  
1. **Identify the key's color** (e.g., K1 → G, K2 → R, K3 → B).  
2. **Locate the two cards of the key's color** in the queue.  
3. **Determine the positional rule**:  
   - **SPLIT**: One card in each half (positions 1–3 and 4–6).  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
4. **Apply the positional rule**:  
   - **SPLIT**: Move the left card to the front (position 1) and the right card to the back (position 6).  
   - **BOTH_LEFT**: Swap the cards to positions 1–3.  
   - **BOTH_RIGHT**: Swap the cards to positions 4–6.  
5. **Cost one action** for the key press, even if the queue remains unchanged.  

## Verification  
- Check if the queue reflects the color-based rearrangement based on the key's color and positional rule.  
- Confirm that the terminal reward (1) is achieved if the queue matches the goal state.  

## Constraints / Guardrails  
- Each key press consumes one action, regardless of queue changes.  
- The goal state is achieved only if the queue matches the target configuration after a valid key press.  
- The same key and positional rule always apply the same rearrangement logic.  

## Output  
A rearranged queue based on the key's color and positional rule, with a terminal reward of 1 if the goal state is reached.
