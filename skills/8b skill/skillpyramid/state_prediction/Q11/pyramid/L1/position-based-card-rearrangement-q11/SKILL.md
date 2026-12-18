---
name: position-based-card-rearrangement-q11
description: |
  Abstract skill for rearranging cards based on color-key associations and position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) for K1/R, K2/G, K3/B
---

# Position-Based Card Rearrangement for K1(R), K2(G), K3(B) in Q11

## Purpose
Define a unified strategy for rearranging cards based on the color-key association (K1=R, K2=G, K3=B) and position cases (BOTH_LEFT, BOTH_RIGHT, SPLIT). This skill abstracts the common pattern of applying position-specific transformations to achieve the goal state.

## When to Use
- When the queue contains six distinct cards with two of each color (R, G, B).
- When the goal is to reach a target state through key presses that rearrange cards based on their color and position distribution.

## Inputs / Expected Context
- A queue of six cards with positions 1-6.
- A color-key mapping: K1=R, K2=G, K3=B.
- The current positions of the two cards for the color associated with the pressed key.
- The position case (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the distribution of the color cards.

## Workflow
1. **Identify the color-key pair**: Determine which key (K1, K2, K3) is pressed and its associated color (R, G, B).
2. **Assess position case**: Check if the two cards of the color are in BOTH_LEFT (positions 1-3), BOTH_RIGHT (positions 4-6), or SPLIT (one in each half).
3. **Apply position-specific rules**:
   - **BOTH_LEFT**: Move the left card to the right half (positions 4-6) while preserving the right card's position.
   - **BOTH_RIGHT**: Move the right card to the left half (positions 1-3) while preserving the left card's position.
   - **SPLIT**: Move the card in the left half to the right half (or vice versa) based on the key's defined transformation.
4. **Execute the rearrangement**: Update the queue by applying the rule for the identified case, ensuring the same key and case always use the same transformation.
5. **Repeat**: Continue applying rules until the target state is reached or the budget is exhausted.

## Verification
- Confirm the queue changes align with the expected position case transformation for the pressed key.
- Validate that the same key and case consistently apply the same rule across steps.
- Ensure the final state matches the goal state if the target is achieved.

## Constraints / Guardrails
- Rules are context-dependent on the color-key association and position case.
- Each key and case pair must use the same rearrangement rule across all steps in a trajectory.
- Actions that leave the queue unchanged still cost one action.
- The same color may appear in multiple keys (e.g., R for K1 and G for K2), but each key's rules are independent.

## Output
- A transformed queue reflecting the position-specific rearrangement for the pressed key and its associated color.
