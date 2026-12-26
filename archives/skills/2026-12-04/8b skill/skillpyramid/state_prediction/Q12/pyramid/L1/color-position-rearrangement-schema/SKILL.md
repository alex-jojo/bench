---
name: color-position-rearrangement-schema
description: |
  Abstract schema for rearranging card queues based on color-position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) using color-specific rules
---

### Skill: Color-Position Based Rearrangement Schema

**Purpose**  
Provide a unified framework for rearranging card queues by applying color-specific rules based on the positional distribution of cards (BOTH_LEFT, BOTH_RIGHT, SPLIT).

**When to Use**  
- When the queue contains six distinct cards with two of each color (R, B, G).  
- When the goal requires manipulating card positions via key presses (K1, K2, K3) tied to specific colors.  
- When the same key-color pair consistently applies the same rearrangement rule for identical position cases.

**Inputs / Expected Context**  
- A queue of six cards with two cards per color (R, B, G).  
- A key-color mapping (K1: B, K2: G, K3: R).  
- A current state of the queue with card positions (1–6).  

**Workflow**  
1. **Identify the color** associated with the pressed key (e.g., K1 → Blue).  
2. **Determine the positional case** of the two cards of that color:  
   - **BOTH_LEFT**: Both cards are in positions 1–3.  
   - **BOTH_RIGHT**: Both cards are in positions 4–6.  
   - **SPLIT**: One card in each half.  
3. **Apply the color-specific rule** for the identified case:  
   - **BOTH_LEFT**: Move both cards to the right half (positions 4–6).  
   - **BOTH_RIGHT**: Move both cards to the left half (positions 1–3).  
   - **SPLIT**: Swap the left card to the right half (position 4–6) or move the right card to the left half (position 1–3), depending on the color.  
4. **Repeat** until the target state is achieved or the action budget is exhausted.  

**Verification**  
- Confirm that the rearrangement follows the same rule for the same key-color pair and position case.  
- Validate that the queue state changes predictably (e.g., cards move to opposite halves or swap positions).  

**Constraints / Guardrails**  
- **Consistency**: The same key-color pair must use the same rule for identical position cases.  
- **Action Cost**: Even if the queue remains unchanged, the action still consumes one budget unit.  
- **Edge Cases**: Rules apply only to observed cases; untested scenarios (e.g., K1 in SPLIT) may require additional data.  

**Output**  
- A rearranged queue state reflecting the applied color-position rule.  
- A reward of 1 if the target state is reached within the action budget.
