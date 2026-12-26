---
name: color-driven-positional-rearrangement
description: |
  Abstract skill capturing color-specific positional logic for card rearrangement based on key presses and card distribution
---

### Color-Driven Positional Rearrangement

**Purpose**  
Define a high-level framework for rearranging card queues using color-specific rules that depend on positional cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) and color pairing (G-R, R-B, B-G).

**When to Use**  
- When resolving card queues with six distinct cards and three color pairs (G-R, R-B, B-G).  
- When applying key presses (K1, K2, K3) to achieve target states within a budget.  

**Inputs / Expected Context**  
- A queue of six cards with two cards per color (G, R, B).  
- A key press (K1, K2, K3) associated with a color (G, R, B).  
- A positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the distribution of the color's cards.  

**Workflow**  
1. **Identify the color** of the pressed key (K1: G, K2: R, K3: B).  
2. **Determine the positional case** for the color's cards:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in each half.  
3. **Apply the positional rule** for the color and case:  
   - **BOTH_LEFT**: Move the color's cards to the right half (positions 4–6).  
   - **BOTH_RIGHT**: Move the color's cards to the left half (positions 1–3).  
   - **SPLIT**: Move the left card of the color further left (toward position 1) while preserving the right card's position.  
4. **Repeat** until the target state is achieved or the budget is exhausted.  

**Verification**  
- Confirm the queue state changes as expected by the positional rules.  
- Ensure the same key and case consistently apply the same rearrangement logic.  

**Constraints / Guardrails**  
- **Untested Cases**: Rules for SPLIT cases may vary depending on card order or prior actions.  
- **Consistency**: The same key and case must use identical rearrangement rules across all instances.  
- **Action Cost**: Each press costs one action, even if the queue remains unchanged.  

**Output**  
- A rearranged queue state based on the applied color-specific positional rules.
