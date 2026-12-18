---
name: state-prediction-q09-h12
description: |
  Skill: Color-specific card movement rules for K1 (R) and K3 (G) using position-based framework
---

### Skill: Color-specific card movement rules for K1 (R) and K3 (G) using position-based framework

**Supported Rules:**
- **K3 (G):**
  - **BOTH_LEFT**: Move the right G card to the right half.  
    *Example:* Step 4: G cards both left (positions 2 and 3). Pressing K3 moves G39 (position 3) to position 4 (right).  
  - **SPLIT**: Move the right G card to the left half.  
    *Example:* Step 2: G cards split (positions 1 and 5). Pressing K3 moves G39 (position 5) to position 4 (left).  
  - **BOTH_RIGHT**: Not observed in this trajectory.  

- **K1 (R):**  
  - **BOTH_LEFT**: Move the right R card to the right half.  
    *Example:* Step 1: R cards at positions 2 and 3 (left). Pressing K1 moves R61 (position 3) to position 6 (right).  
  - **SPLIT**: Not observed.  

**Unresolved Cases:**  
- **K3 (G) when BOTH_RIGHT**: No data to infer behavior.  
- **K1 (R) when SPLIT or BOTH_RIGHT**: No data to infer behavior.  

**Workflow:**
1. [reuse skill: position-based-rearrangement | when: determining card position cases | provides: split/both-left/both-right detection]
2. Apply color-specific movement rules:
   - For K3 (G): 
     - BOTH_LEFT → move right G to right half
     - SPLIT → move right G to left half
   - For K1 (R): 
     - BOTH_LEFT → move right R to right half
3. Execute position swaps while preserving queue order constraints

**Verification:**
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

**Constraints / Guardrails:**
- Color-specific rules must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action

**Output:**
Rearranged queue with cards moved according to position-based rules and color-specific movement logic for K1 (R) and K3 (G).
