---
name: key-press-rearrangement-color-queue-pattern
description: |
  High-level abstraction of color-based queue manipulation through key presses, synthesizing common rules across all lower-level skills.
---

### Skill Output  

**Purpose**  
This skill abstracts the shared procedural schema of using color inspections (K1-G, K2-R, K3-B) to trigger rearrangements based on card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT). It defines the overarching pattern of color-based queue manipulation.  

**When to Use**  
- When a key press (K1, K2, K3) is applied to a queue with two cards of the inspected color.  
- When the color cards are in split (one in each half) or both in the same half (BOTH_LEFT/BOTH_RIGHT) positions.  

**Inputs / Expected Context**  
- A queue of six cards with two cards of the inspected color (G, R, or B).  
- The inspected color (K1-G, K2-R, K3-B) and the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

**Workflow**  
1. **Inspect Color**: Identify the color associated with the key press (G, R, or B).  
2. **Determine Branch**: Check if the two cards of the color are:  
   - **SPLIT**: One in the first half (positions 1–3), one in the second half (positions 4–6).  
   - **BOTH_LEFT**: Both in the first half.  
   - **BOTH_RIGHT**: Both in the second half.  
3. **Apply Rearrangement Rule**:  
   - **SPLIT**: Move the left card to the front (position 1) or swap with adjacent cards (context-dependent).  
   - **BOTH_LEFT/BOTH_RIGHT**: Swap the two cards with cards in the opposite half or within their own half (specific rules vary by color and branch).  
4. **Update Queue**: Rearrange the queue according to the rule, preserving the six distinct card IDs.  

**Verification**  
- Confirm that the rearrangement aligns with the observed patterns in all lower-level skills (e.g., K1-G in SPLIT moves left G to position 1).  
- Ensure that the terminal reward (1 for reaching a target, 0 otherwise) is consistent with the applied rules.  

**Constraints / Guardrails**  
- Rules are derived from observed trajectories and may require further testing for edge cases (e.g., K3-B in BOTH_LEFT).  
- The same key and branch always use the same rearrangement rule.  
- Unresolved cases (e.g., K3-B in BOTH_LEFT) are not explicitly defined in this abstract skill.  

**Output**  
A high-level pattern for color-based queue manipulation, enabling the synthesis of lower-level skills into a unified framework for key press actions.
