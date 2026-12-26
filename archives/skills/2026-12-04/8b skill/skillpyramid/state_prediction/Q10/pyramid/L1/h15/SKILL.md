---
name: state-prediction-q10-h15
description: |
  Card Rearrangement Rules Based on Color Position with Shared Logic
---

### Provisional Skill: Card Rearrangement Rules Based on Color Position

**Purpose**  
Apply position-dependent card swaps using a shared atomic skill for color-specific rearrangement.

**When to Use**  
- When executing key presses (K1/K2/K3) for colors with two cards in the queue  
- When the cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT position cases  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
1. Identify both cards of the target color in the queue.  
2. Determine their position case: BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
3. [reuse skill: position-based-card-rearrangement | when: color and position case | provides: position-dependent swaps]  

**Verification**  
- Confirm card positions change according to the position case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Output**  
- Updated queue state with cards rearranged per the position case rule  

**Unresolved Cases**  
- **K2 (Blue) in BOTH_RIGHT (positions 4–6):** Step 5 shows no direct movement of B cards, but the first two positions changed. This could imply a secondary interaction (e.g., swapping with other cards), but the exact rule remains unclear.
