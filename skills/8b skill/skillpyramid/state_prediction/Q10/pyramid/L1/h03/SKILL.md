---
name: state-prediction-q10-h03
description: |
  Skill: Color-Specific Rearrangement Rules for Key Presses with Shared Position Logic
---

### Skill: Color-Specific Rearrangement Rules for Key Presses with Shared Position Logic

**Purpose**  
Apply color-specific card rearrangement rules using a shared position-based framework for key presses.

**When to Use**  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
1. Map the pressed key to its assigned color:  
   - K1 → Green  
   - K2 → Blue  
   - K3 → Red  
2. [reuse skill: position-based-card-rearrangement | when: color-specific key press | provides: position-based swaps]  

**Verification**  
- Confirm card positions change according to the case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Output**  
- Updated queue state with cards rearranged per the position case rule
