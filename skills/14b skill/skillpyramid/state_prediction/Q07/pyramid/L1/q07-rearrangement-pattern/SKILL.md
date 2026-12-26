---
name: q07-rearrangement-pattern
description: |
  Abstract framework for conditional queue rearrangement in Instance Q07 based on key-branch logic
---

# Q07 Rearrangement Pattern

## Purpose
Define a generalized decision framework for predicting queue transformations in Instance Q07 by applying key-specific (K1-K3) rearrangement rules conditioned on card position branches (BOTH_LEFT/SPLIT/BOTH_RIGHT). This pattern encapsulates the procedural schema shared across all lower-level state prediction skills.

## When to Use
Use when executing key presses (K1-K3) in Instance Q07 and needing to determine the resulting queue state based on the spatial distribution of inspected colors (B/R/G). This pattern applies to any trajectory where color-specific permutation rules have been validated.

## Inputs / Expected Context
- Current queue state (6 distinct cards)
- Key pressed (K1, K2, or K3)
- Inspection color map: {"K1": "B", "K2": "R", "K3": "G"}
- Card positions (1-6 from front to back)
- Access to lower-level skills defining key-branch permutation rules

## Workflow
1. **Identify Inspection Color**  
   Use the inspection_colors map to determine the color inspected by the pressed key (K1=B, K2=R, K3=G).

2. **Determine Card Distribution Branch**  
   Locate the two cards of the inspection color in the current queue:  
   - **BOTH_LEFT**: both cards in positions 1-3  
   - **SPLIT**: one card in 1-3, one in 4-6  
   - **BOTH_RIGHT**: both cards in positions 4-6  

3. **Apply Key-Specific Permutation Rule**  
   Select the appropriate permutation rule from the corresponding lower-level skill (e.g., `state-prediction-q07-h01` for K1-BOTH_LEFT).  
   - Each key (K1-K3) has unique rearrangement patterns for each branch  
   - Permutation rules are derived from observed trajectories (H01-H20)  

4. **Construct Next State**  
   Generate the next_state by copying cards from the original queue according to the permutation order defined by the selected rule.

## Verification
- Confirm the new queue matches expected state transitions from validated trajectories (e.g., H01-H20)  
- Ensure branch determination aligns with the current card positions  
- For unresolved cases (e.g., K3-BOTH_RIGHT in H01), avoid assumptions beyond observed data  

## Constraints / Guardrails
- Branch determination must be accurate (based on current card positions)  
- Avoid applying rules for unobserved branches (e.g., K1-BOTH_RIGHT if no data exists)  
- Recognize that some permutations may vary between trajectories but follow consistent key/branch logic  

## Output
Predicted next_state queue configuration after applying the key-specific rearrangement rule for the identified branch
