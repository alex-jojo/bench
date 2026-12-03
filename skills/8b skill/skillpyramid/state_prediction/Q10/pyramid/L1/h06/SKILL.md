---
name: state-prediction-q10-h06
description: |
  Skill for executing color-based card rearrangements using position-dependent key presses with atomic skill delegation
---

### Skill: Color-Based Card Rearrangement via Position Cases

**Purpose**  
Execute card rearrangements based on color-specific position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) using key presses and delegated atomic operations.

**When to Use**  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
1. Identify both cards of the target color in the queue.  
2. Determine their position case: BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
3. [reuse skill: position-based-card-rearrangement | when: position case identified | provides: color-specific rearrangement]  
4. Confirm the queue state updates per the atomic skill's rules.  

**Verification**  
- Confirm card positions change according to the position case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Caveats**  
- A single example cannot confirm rules for all scenarios  
- The observed effects may vary based on the initial queue configuration  
- Specific rules (e.g., swapping R with G in BOTH_RIGHT) may require additional context
