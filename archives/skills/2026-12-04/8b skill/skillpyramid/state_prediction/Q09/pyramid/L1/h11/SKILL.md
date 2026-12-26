---
name: state-prediction-q09-h11
description: |
  Predicts card position state and applies movement rules via reusable card-position-state-and-movement skill
---

## Provisional Skill: Key Press Effects Based on Card Positioning with Reuse

**Supported Rules:**  
- **Split Configuration (Left and Right):** When a key is pressed and the associated color's cards are split (one in left half, one in right half), the shared skill handles position state detection and movement logic.  
  - **Example:**  
    - **K1 (R)** in trajectory H11: R42 (position 3) → right half (position 4), R99 (position 6) → left half (position 1).  
    - **K2 (B)** in trajectory H11: B21 (position 5) → left half (position 1), B70 (position 2) → right half (position 2).  
    - **K3 (G)** in trajectory H11: G69 (position 3) → right half (position 6), G87 (position 5) → left half (position 4).  

**Unresolved Cases:**  
- **Inconsistent Behavior:** In step 4 of trajectory H11, pressing **K2 (B)** with split configuration (B21 at position 1, B70 at position 6) left the queue unchanged. This may indicate edge cases where cards at extremes (positions 1/6) do not move, as documented in the shared skill's constraints.  

**Applicability:**  
This skill delegates to the shared skill for position state detection and movement logic, applying it to all keys (K1: R, K2: B, K3: G) when split configurations occur.  

[reuse skill: card-position-state-and-movement | when: determining position state and applying movement rules | provides: position-based card rearrangement]

## Purpose
Predicts card position states and applies movement rules using a shared atomic skill for consistent position analysis.

## When to Use  
- When a key press requires rearranging cards based on their position relative to the queue halves.

## Inputs / Expected Context  
- Key (K1, K2, K3)  
- Color (R, B, G)  
- Current positions of the two cards of the color in the queue  

## Workflow  
1. **Detect Position State**: Use the shared skill to determine if the color's cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT configuration.  
2. **Apply Movement Logic**: Delegate to the shared skill's movement rules for the key and state, ensuring consistent behavior across all keys.  

## Verification  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

## Constraints / Guardrails  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

## Output  
- Updated queue state after applying the movement rule for the key and state.
