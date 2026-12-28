---
name: key-press-rearrangement-color-position
description: |
  Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.
---

# Key Press Rearrangement Based on Color and Card Position  

## Purpose  
Coordinates key presses to rearrange cards by color and positional grouping (left, right, split) according to predefined rules.  

## When to Use  
When a key press action (K1/B, K2/G, K3/R) is executed, and the cards of the key's color are in a specific positional state (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

## Inputs / Expected Context  
- Current queue of six cards (positions 1–6).  
- Active key (K1, K2, or K3) and its assigned color (B, G, R).  
- Positional state of the key's color cards (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

## Workflow  
1. **Identify Key and Color**: Determine the key (K1/B, K2/G, K3/R) and its assigned color.  
2. **Assess Card Positions**: Check the current positions of the two cards of the key's color.  
3. **Apply Rearrangement Rule**:  
   - **BOTH_LEFT**: Swap or move the cards to the left half (positions 1–3).  
   - **BOTH_RIGHT**: Swap or move the cards to the right half (positions 4–6).  
   - **SPLIT**: Swap or move the cards between halves (e.g., left card to right half, right card to left half).  
4. **Execute Action**: Perform the specified rearrangement on the queue.  
5. **Verify Outcome**: Confirm the action aligns with the key's color and positional state rules.  

## Verification  
- Check that the key's color cards are in the expected positional state before the press.  
- Confirm the rearrangement matches the documented rules for the key's color and branch.  
- Ensure the queue reflects the correct card positions after the action.  

## Constraints / Guardrails  
- Rules apply only to the key's assigned color and its positional state.  
- Untested cases (e.g., SPLIT for K1 when both cards are in the right half) may require additional validation.  
- The same key and branch use consistent rearrangement rules across all instances.  

## Output  
A rearranged queue reflecting the key press action based on color and positional grouping, adhering to the documented rules for the key's color and branch.
