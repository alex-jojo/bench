---
name: state-prediction-q10-h12
description: |
  Delegates to atomic position-based card rearrangement logic for color-specific key presses
---

### Skill: Color-Specific Rearrangement Rules Based on Positional Cases

**Purpose**  
Delegate to atomic position-based card rearrangement logic for color-specific key presses.

**When to Use**  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
3. [reuse skill: position-based-card-rearrangement | when: color-specific position case | provides: standardized card movement]  

**Verification**  
- Confirm card positions change according to the case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Output**  
- Updated queue state with cards rearranged per the position case rule
