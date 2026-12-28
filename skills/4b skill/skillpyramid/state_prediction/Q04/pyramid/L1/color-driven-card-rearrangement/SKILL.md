---
name: color-driven-card-rearrangement
description: |
  **High-level pattern for color-specific card repositioning based on key-activated branch rules (BOTH_LEFT, BOTH_RIGHT, SPLIT)**
---

# Color-Driven Card Rearrangement  

## Purpose  
A general framework for manipulating card queues by applying color-specific rules based on key presses and card position splits.  

## When to Use  
- When a key press (K1: R, K2: G, K3: B) is triggered.  
- When two cards of the inspected color are in specific positional relationships (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

## Inputs / Expected Context  
- A queue of six cards with two cards of each color (R, G, B).  
- A key press (K1, K2, K3) specifying the color to act on.  
- The current positions of the two cards of the inspected color.  

## Workflow  
1. **Identify the color** associated with the key press (K1: R, K2: G, K3: B).  
2. **Determine the branch** (BOTH_LEFT, BOTH_RIGHT, SPLIT) based on the positions of the two cards:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in each half.  
3. **Apply the color-specific rearrangement rule** for the branch:  
   - **BOTH_LEFT**: Swap cards within the left half.  
   - **BOTH_RIGHT**: Swap cards within the right half.  
   - **SPLIT**: Move the right card to the left half or front, and the left card to the right half or end (varies by color).  
4. **Update the queue** according to the rule, ensuring the two cards of the inspected color are repositioned.  

## Verification  
- Check if the two cards of the inspected color are in the expected positions after the press.  
- Confirm the queue matches the target state (if applicable).  

## Constraints / Guardrails  
- Rules apply only when the two cards of the inspected color are in the specified branch.  
- No action is taken if the cards are not in the expected positional relationship.  
- Edge cases (e.g., untested branch combinations) may require additional rules.  

## Output  
A modified queue where the two cards of the inspected color are rearranged based on the key press and branch rules.
