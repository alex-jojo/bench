---
name: color-based-card-rearrangement-logic
description: |
  Abstract schema for conditional card swaps/moves based on color distribution and position halves.
---

# Color-Based Card Rearrangement Logic  

## Purpose  
Define the structural pattern for manipulating card positions via key presses, where actions depend on the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of inspected color pairs.  

## When to Use  
Apply when executing key presses (K1/B, K2/G, K3/R) to rearrange cards in a queue of six distinct cards, where each color occurs twice.  

## Inputs / Expected Context  
- A queue of six cards with distinct IDs and colors (R, B, G).  
- Inspection rules mapping keys to colors (K1→B, K2→G, K3→R).  
- Prior knowledge of the card positions (1–6) and their color distribution.  

## Workflow  
1. **Identify the inspected color** based on the key pressed (K1: B, K2: G, K3: R).  
2. **Determine the spatial configuration** of the two cards of that color:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **SPLIT**: One card in positions 1–3, one in 4–6.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
3. **Execute a position-dependent transformation** specific to the color and configuration. The exact transformation (swap, rotate, move) is determined by lower-level skills but follows the conditional logic of this schema.  

## Verification  
- Confirm that the transformation aligns with the observed rules for the specific color and configuration.  
- Ensure the queue state changes according to the color-specific logic without violating constraints (e.g., card IDs remain distinct).  

## Constraints / Guardrails  
- Transformations are contingent on the exact configuration of the inspected color’s cards.  
- Unobserved configurations (e.g., untested splits or both-half states) may require additional validation.  
- This schema does not enforce identical operations across skills; it captures the shared structural logic.  

## Output  
A rearranged queue state resulting from the application of color-specific, position-dependent rules triggered by key presses.
