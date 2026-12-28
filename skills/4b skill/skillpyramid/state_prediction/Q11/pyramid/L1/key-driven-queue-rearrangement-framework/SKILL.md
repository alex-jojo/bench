---
name: key-driven-queue-rearrangement-framework
description: |
  **Key-Driven Queue Rearrangement Framework**
---

# Key-Driven Queue Rearrangement Framework

## Purpose  
A unified framework for managing key-press effects on card queues based on color-specific rules and positional cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).  

## When to Use  
- When keys (K1: Red, K2: Green, K3: Blue) trigger rearrangements of the queue.  
- When the goal is to reach a target queue state through key-press actions.  

## Inputs / Expected Context  
- Current queue state (6-card sequence).  
- Key press (K1, K2, K3) and its associated color.  
- Positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT) for the color’s cards.  

## Workflow  
1. **Identify the color’s cards**: Locate the two cards of the pressed key’s color.  
2. **Determine the positional case**: Check if the cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
3. **Apply color-specific rules**:  
   - **BOTH_LEFT**: Move cards to the right half (e.g., swap positions 1–3 to 2–4).  
   - **BOTH_RIGHT**: Move cards to the left half (e.g., swap positions 4–6 to 4–6 or reverse).  
   - **SPLIT**: Swap cards between halves (e.g., move left card to front of first half, right card to front of second half).  
4. **Rearrange the queue**: Execute the rule to modify the queue state.  
5. **Check for goal**: Verify if the target state is reached.  

## Verification  
- Confirm the queue matches the target state after key presses.  
- Validate that rules apply consistently across all tested cases.  

## Constraints / Guardrails  
- Rules must align with observed patterns in trajectories.  
- Untested cases (e.g., K1 in BOTH_LEFT, K3 in SPLIT) require further evidence.  
- Actions must respect the budget and terminal reward conditions.  

## Output  
A rearranged queue state after applying key-press rules, aligned with the target goal.
