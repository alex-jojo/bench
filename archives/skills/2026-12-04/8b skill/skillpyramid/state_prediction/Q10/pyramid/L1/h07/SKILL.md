---
name: state-prediction-q10-h07
description: |
  Skill: Color-Based Rearrangement Rules with Reuse
---

### Skill: Color-Based Rearrangement Rules with Reuse

**Purpose**  
Execute position-dependent card swaps for a color based on its distribution across the queue halves, using a reusable atomic skill.

**When to Use**  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K2: B, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
1. Identify both cards of the target color in the queue.  
2. Determine their position case:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in 1–3, one in 4–6  
3. [reuse skill: position-based-card-rearrangement | when: position case determined | provides: color-specific rearrangement]  
   - Apply the shared atomic skill for position-based rearrangement based on the identified case  

**Verification**  
- Confirm card positions change according to the case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Output**  
- Updated queue state with cards rearranged per the position case rule
