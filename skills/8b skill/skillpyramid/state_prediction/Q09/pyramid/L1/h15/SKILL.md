---
name: state-prediction-q09-h15
description: |
  Skill: Apply color-specific rearrangement rules using position-based case detection
---

### Skill: Apply Color-Specific Rearrangement Rules

#### **Supported Rules**
1. **Key K2 (Blue, B):**  
   - **Case: BOTH_LEFT (both cards in positions 1–3)**  
     - **Rule:** Move the rightmost blue card to the right end (position 6).  
   - **Case: SPLIT (one card in left half, one in right half)**  
     - **Rule:** Move the left card to the next position in the right half, right card to the left half.  

2. **Key K3 (Green, G):**  
   - **Case: SPLIT (one card in left half, one in right half)**  
     - **Rule:** Move the rightmost green card to the left half (positions 1–3).  

3. **Key K1 (Red, R):**  
   - **Case: BOTH_LEFT (both cards in positions 1–3)**  
     - **Rule:** No action (cards remain unchanged).  

#### **Workflow**
1. [reuse skill: position-based-rearrangement | when: determining case | provides: position-based rearrangement]  
2. Apply color-specific movement rules based on case type:  
   - **Split:** Move left card to next position in right half, right card to left half  
   - **Both-left:** Move right card to right half  
   - **Both-right:** Move left card to left half  
3. Execute position swaps according to specific color rules (handled by color-specific skills)

#### **Verification**
Confirm card positions match expected rearrangement patterns for the identified case.

#### **Constraints / Guardrails**
- Movement rules are color-specific and must be implemented in separate skills  
- Always apply the same rule for a given key and case  
- Actions that leave the queue unchanged still cost an action
