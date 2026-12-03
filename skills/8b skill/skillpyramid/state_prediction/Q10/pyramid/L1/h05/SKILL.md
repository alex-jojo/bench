---
name: state-prediction-q10-h05
description: |
  Card Rearrangement Strategy with Position-Based Key Presses
---

### Skill: Card Rearrangement Strategy with Position-Based Key Presses

#### Purpose  
Execute color-specific card rearrangements using position-based rules for K1 (Green), K2 (Blue), and K3 (Red) key presses by delegating to the atomic position-based-card-rearrangement skill.

#### When to Use  
- When a key (K1/K2/K3) is pressed for a color with exactly two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

#### Inputs / Expected Context  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

#### Workflow  
1. Identify the color associated with the pressed key (K1: G, K2: B, K3: R).  
2. Determine the position case of the target color:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in 1–3, one in 4–6  
3. [reuse skill: position-based-card-rearrangement | when: color-specific position case | provides: standardized card movement]  
   - For **K1 (Green)**: Trigger the atomic skill with color G  
   - For **K2 (Blue)**: Trigger the atomic skill with color B  
   - For **K3 (Red)**: Trigger the atomic skill with color R  

#### Verification  
- Confirm card positions align with the atomic skill's defined rules for the key-color pair  
- Ensure the same key-case pair follows the same rearrangement logic  

#### Constraints / Guardrails  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined position cases  
- Assumes consistent behavior for the same key-case pair  

#### Output  
- Updated queue state with cards rearranged per the position case rule
