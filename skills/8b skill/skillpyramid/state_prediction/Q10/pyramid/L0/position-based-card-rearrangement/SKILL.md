---
name: position-based-card-rearrangement
description: |
  Atomic skill for rearranging cards based on color-specific position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) via key presses
---

# Position-Based Card Rearrangement

## Purpose  
Execute position-dependent card swaps for a color based on its distribution across the queue halves.

## When to Use  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

## Inputs / Expected Context  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

## Workflow  
1. Identify both cards of the target color in the queue.  
2. Determine their position case:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in 1–3, one in 4–6  
3. Apply color-specific rearrangement rules:  
   - **BOTH_LEFT**: Move both cards to the right half (positions 4–6)  
   - **BOTH_RIGHT**: Move both cards to the left half (positions 1–3)  
   - **SPLIT**: Move the left card to the right half, leave the right card in place  

## Verification  
- Confirm card positions change according to the case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

## Constraints / Guardrails  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

## Output  
- Updated queue state with cards rearranged per the position case rule

[reuse skill: position-based-card-rearrangement | when: position-based-card-rearrangement | provides: position-based-card-rearrangement]
