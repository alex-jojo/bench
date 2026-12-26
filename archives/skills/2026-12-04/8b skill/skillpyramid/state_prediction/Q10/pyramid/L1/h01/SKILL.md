---
name: state-prediction-q10-h01
description: |
  Skill: Orchestrates Position-Based Card Rearrangement using atomic color-key rules
---

### Skill: Orchestrates Position-Based Card Rearrangement

**Purpose**  
Delegate card rearrangement logic to a reusable atomic skill based on color-key position cases.

**When to Use**  
- When executing trajectory H01  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT position cases  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
1. Identify both cards of the target color in the queue.  
2. Determine their position case: BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
3. [reuse skill: position-based-card-rearrangement | when: color-key position case | provides: position-dependent card movement]  
4. Confirm the rearrangement follows the defined rules for the key-case pair.  

**Verification**  
- Validate that card positions change according to the position case rule  
- Ensure the same key-case pair follows the same rearrangement logic  
- Confirm terminal reward (reward: 1) is achieved through valid steps  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Relies on the atomic skill's consistent behavior for key-case pairs  
- Does not handle card swaps beyond the defined cases  

**Output**  
- Updated queue state with cards rearranged per the position case rule  
- Confirmed successful execution of trajectory H01
