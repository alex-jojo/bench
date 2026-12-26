---
name: key-color-position-rearrangement
description: |
  High-level pattern of rearranging cards based on color and position when a key is pressed.
---

### Purpose  
This skill abstracts the common task schema of rearranging cards based on color and position when a key is pressed, using the inspection_colors (G/B/R) and positional cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

### When to Use  
- When a key (K1, K2, or K3) is pressed, and the two cards of the assigned color are in a specific positional state (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

### Inputs / Expected Context  
- The current queue of six cards.  
- The color assigned to the pressed key (G/B/R).  
- The positional state of the two cards of the assigned color (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

### Workflow  
1. **Identify the color** assigned to the pressed key (K1: G, K2: B, K3: R).  
2. **Determine the positional state** of the two cards of that color:  
   - **BOTH_LEFT**: Both cards are in positions 1–3.  
   - **BOTH_RIGHT**: Both cards are in positions 4–6.  
   - **SPLIT**: One card is in positions 1–3, the other in 4–6.  
3. **Rearrange the cards** based on the color and positional state:  
   - **BOTH_LEFT/BOTH_RIGHT**: Move the cards to the opposite half (e.g., BOTH_LEFT → move to right half, BOTH_RIGHT → move to left half).  
   - **SPLIT**: Swap the cards to each other’s halves (e.g., left card moves to right half, right card moves to left half).  
4. **Apply the same rule** for all keys and cases, ensuring consistency in rearrangement logic.  

### Verification  
- Confirm that the queue reflects the expected rearrangement based on the key’s color and the cards’ positions.  
- Check that the goal state is reached through a sequence of valid key presses.  

### Constraints / Guardrails  
- The same key and case always use the same rearrangement rule.  
- Pressing a key may leave the queue unchanged if the cards are already in the correct positions for the goal.  
- The exact mechanics of rearrangement (e.g., swapping, moving to ends) may vary but are determined by the color and positional state.  

### Output  
A rearranged queue of six cards, with the two cards of the pressed key’s color adjusted based on their positional state (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
