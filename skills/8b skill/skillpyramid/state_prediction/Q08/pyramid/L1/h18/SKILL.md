---
name: state-prediction-q08-h18
description: |
  Applies key-specific rearrangement rules using card-position-based logic to modify queue states for K1 (G), K2 (R), and K3 (B)
---

# Skill: Key-Specific Rearrangement Rules with Position-Based Logic

## Purpose
Apply color-specific rearrangement rules for keys K1 (G), K2 (R), and K3 (B) using a shared card-position-based logic to determine transformations based on card positions (BOTH_LEFT/BOTH_RIGHT/SPLIT).

## When to Use
- When pressing keys K1, K2, or K3 to trigger color-specific rearrangements
- When the queue contains exactly two cards of the target color (G, R, or B)
- When the color's cards are in positions 1-3 (left half) or 4-6 (right half)

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Key identifier (K1, K2, or K3) to determine target color
- No additional inputs required for position analysis

## Workflow
1. **Determine Target Color**:  
   - K1 → Green (G)  
   - K2 → Red (R)  
   - K3 → Blue (B)  

2. **Reuse Position Logic**:  
   [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]  

3. **Apply Key-Specific Rules**:  
   - **K3 (B)**:  
     - **SPLIT**: Move left B to position 1, right B to position 3 (overrides shared rule for demonstration).  
     - **BOTH_LEFT**: No explicit rule; further testing required.  
   - **K1 (G)**:  
     - **BOTH_RIGHT**: Move left G to position 1 (matches shared rule).  
     - **Unresolved**: Non-adjacent G cards in second half require testing.  
   - **K2 (R)**:  
     - **SPLIT**: Move left R to position 2, right R to position 4 (overrides shared rule for demonstration).  
     - **Unresolved**: Both R cards in first half require testing.  

## Verification
- Confirm positions of target color cards before and after transformation
- Validate that transformations align with key-specific rules or shared logic
- Ensure the queue length remains 6 cards

## Constraints / Guardrails
- Requires exactly two cards of the target color
- Overrides shared logic for key-specific cases (e.g., K3 SPLIT to position 3)
- Cannot be used for colors with fewer than two cards or ambiguous positions
- Depends on card-position-based-rearrangement for position analysis

## Output
- Modified queue state after applying key-specific or shared position-based transformations
