---
name: color-based-card-rearrangement-rule
description: |
  Generalized rule for rearranging cards based on color and position, applicable across all key presses and configurations.
---

### Skill: Color-Based Card Rearrangement Rule

**Purpose**  
Define a universal schema for key-press-induced card swaps, where each key (K1, K2, K3) governs its assigned color (B, G, R) and rearranges cards based on their spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT).

**When to Use**  
- When a key press is required to alter the queue state by moving or swapping cards of its assigned color.  
- When the color's card positions are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT).  

**Inputs / Expected Context**  
- Current queue state with six distinct card IDs.  
- Key press (K1, K2, K3) and its assigned color (B, G, R).  
- Card positions categorized as BOTH_LEFT (1–3), BOTH_RIGHT (4–6), or SPLIT (one in each half).  

**Workflow**  
1. **Identify Target Color**: Determine the color assigned to the pressed key (K1→B, K2→G, K3→R).  
2. **Assess Position Distribution**: Check if the color's cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
3. **Apply Rearrangement Logic**:  
   - **BOTH_LEFT**: Move the rightmost card to the right half (position 6).  
   - **BOTH_RIGHT**: Move the leftmost card to the left half (position 1).  
   - **SPLIT**: Swap the left and right cards, or move the right card to the left half (depending on key).  
4. **Execute Action**: Perform the rearrangement while preserving the same key-case rule (e.g., K1 in SPLIT always swaps left and right cards).  

**Verification**  
- Confirm the queue state changes as per the rule (e.g., card positions shift or swap).  
- Validate that the same key and case consistently produce identical outcomes across trials.  

**Constraints / Guardrails**  
- The rule assumes consistent behavior for the same key and case (as per problem constraints).  
- Untested cases (e.g., K2 in BOTH_RIGHT) may require additional validation.  
- The rule does not specify exact swap mechanics for all scenarios, relying on lower-level skills for specifics.  

**Output**  
- Updated queue state reflecting the rearrangement of the target color's cards.  
- A reusable schema for deriving specific rules from observed patterns (e.g., h01–h20).
