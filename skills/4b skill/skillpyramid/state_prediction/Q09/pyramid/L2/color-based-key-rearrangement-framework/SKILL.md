---
name: color-based-key-rearrangement-framework
description: |
  **Color-Based Key Rearrangement Framework**
---

## Purpose
A high-level abstraction defining the structural logic for color-driven key press actions, enabling lower-level skills to implement specific rearrangement rules based on color and position states.

## When to Use
When a key press requires rearranging two cards of a specific color based on their positions in the queue, and the goal is to generalize the interaction between color mappings, position analysis, and action execution.

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Key pressed (K1, K2, or K3)
- Color mapping: K1=R, K2=B, K3=G
- Position analysis: BOTH_LEFT, BOTH_RIGHT, or SPLIT

## Workflow
1. **Color Assignment**: Map the pressed key to its corresponding color (R/B/G).  
2. **Card Localization**: Identify the positions of the two cards of the assigned color in the queue.  
3. **Position Analysis**: Determine the relationship between the cards:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in each half  
4. **Rule Application**: Execute the color-specific rearrangement rule derived from lower-level skills, ensuring the queue maintains six distinct cards.  
5. **Action Execution**: Rearrange cards according to the derived rule, preserving the queue's integrity.  

## Verification
- Confirm that the rearrangement aligns with the color and position rules.  
- Validate that the action results in a valid queue state (six distinct cards).  

## Constraints / Guardrails
- The exact mechanics of rearrangement depend on the color and position state.  
- This skill abstracts the lower-level rules but does not specify individual action details.  
- The terminal reward is determined by the specific implementation of the rules.  

## Output
A generalized framework for color-based key press logic, compatible with all lower-level skills (h01-h20). This framework ensures consistency in how color, position, and action interact across different scenarios.
