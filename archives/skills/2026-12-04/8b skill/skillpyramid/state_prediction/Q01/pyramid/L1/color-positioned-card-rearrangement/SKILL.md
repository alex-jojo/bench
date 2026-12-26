---
name: color-positioned-card-rearrangement
description: |
  Abstract skill for rearranging cards based on color and positional context
---

### Skill: Color-Positioned Card Rearrangement

**Purpose**  
Define a high-level framework for rearranging card queues using color-specific key presses, where actions depend on whether cards are in split, both-left, or both-right positional cases.

**When to Use**  
- When the queue contains six distinct cards with two of each color (R, B, G).  
- When key presses (K1, K2, K3) correspond to colors (R, B, G) and trigger rearrangements based on card positions.  

**Inputs / Expected Context**  
- A queue of six cards with two of each color.  
- A key press (K1, K2, or K3) indicating the color to act on.  
- The positional case of the target color: split (one card in each half), both-left (positions 1–3), or both-right (positions 4–6).  

**Workflow**  
1. **Identify the target color** via the key press (K1 = R, K2 = B, K2 = G).  
2. **Determine the positional case** of the two cards of that color:  
   - **Split**: One card in positions 1–3, one in 4–6.  
   - **Both-left**: Both cards in positions 1–3.  
   - **Both-right**: Both cards in positions 4–6.  
3. **Apply the rearrangement rule** for the key and positional case:  
   - **Split**: Swap or move cards to specific halves (e.g., move right card to end).  
   - **Both-left/both-right**: Swap cards, move to ends, or prioritize based on initial order.  
4. **Verify the action** by checking the queue state post-rearrangement.  

**Verification**  
- Confirm the queue state matches the expected rearrangement for the key and positional case.  
- Ensure the same key and case consistently apply the same rule across scenarios.  

**Constraints / Guardrails**  
- The exact rearrangement behavior (e.g., swapping, moving to ends) depends on the specific skill implementation.  
- Untested cases (e.g., K2 in both-left) may require further validation.  
- The same key and case must use the same rule for consistency.  

**Output**  
- A modified queue state reflecting the rearrangement based on the key press and positional context.
