---
name: state-prediction-q09-h16
description: |
  Skill implementing color-specific movement rules for K1 (R), K2 (B), and K3 (G) after detecting position cases via the position-based-rearrangement framework
---

### Skill: Color-Specific Movement Rules for Key Presses

**Supported Rules:**

1. **Key K3 (G):**
   - **BOTH_LEFT**: Move both green cards to the right by one position.  
     *Example:* In step 1, G14 (pos 2) and G16 (pos 3) moved to positions 3 and 4.  
   - **SPLIT**: Move the right green card to the left by one position.  
     *Example:* In step 3, G14 (pos 4) moved to position 3, while G16 (pos 1) remained.  
   - **Unresolved**: No observed case for BOTH_RIGHT.  

2. **Key K1 (R):**
   - **SPLIT**: Move both red cards to the right by one position.  
     *Example:* In step 2, R89 (pos 2) and R46 (pos 4) moved to positions 3 and 5.  
   - **Unresolved**: No observed case for BOTH_LEFT or BOTH_RIGHT.  

3. **Key K2 (B):**
   - **BOTH_RIGHT**: No effect (queue remains unchanged).  
     *Example:* In steps 5 and 6, B60 (pos 4) and B82 (pos 5) remained in place.  
   - **SPLIT**: No effect (queue remains unchanged).  
     *Example:* In steps 1–4, split B cards (e.g., B82 at pos 1, B60 at pos 6) remained unchanged.  
   - **Unresolved**: No observed case for BOTH_LEFT.  

**Workflow:**
1. [reuse skill: position-based-rearrangement | when: identifying position cases | provides: general position-based rearrangement framework]
2. Apply color-specific movement rules based on detected case:
   - For K3 (G): 
     - BOTH_LEFT → move both right by 1
     - SPLIT → move right card left by 1
   - For K1 (R): 
     - SPLIT → move both right by 1
   - For K2 (B): 
     - BOTH_RIGHT → no change
     - SPLIT → no change

**Verification:**
Confirm card positions match expected rearrangement patterns for the identified case and color-specific rules.

**Constraints / Guardrails:**
- Movement rules are color-specific and must be implemented in separate skills
- Always apply the same rule for a given key and case
- Actions that leave the queue unchanged still cost an action
- Case detection must use the position-based-rearrangement framework

**Output:**
Rearranged queue with cards moved according to color-specific rules for the identified position case.
