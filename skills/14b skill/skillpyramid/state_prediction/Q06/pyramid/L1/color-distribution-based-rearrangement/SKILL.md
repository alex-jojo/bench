---
name: color-distribution-based-rearrangement
description: |
  Abstract skill for card rearrangement based on color distribution and key-specific transformations
---

# Color Distribution-Based Card Rearrangement  

## Purpose  
Apply position-specific transformations to the queue based on the distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color (G, B, R) for keys K1, K2, and K3.  

## When to Use  
When the queue contains exactly two cards of the inspected color, and their positions fall into one of the three distribution categories (BOTH_LEFT, SPLIT, BOTH_RIGHT).  

## Inputs / Expected Context  
- A queue of six distinct cards with two cards of the inspected color (G, B, or R).  
- The key pressed (K1, K2, or K3) determines the inspected color (G, B, R).  

## Workflow  
1. Identify the inspected color based on the pressed key (K1 → G, K2 → B, K3 → R).  
2. Determine the distribution of the two inspected-color cards:  
   - **BOTH_LEFT**: Both cards are in positions 1–3.  
   - **SPLIT**: One card in positions 1–3, the other in positions 4–6.  
   - **BOTH_RIGHT**: Both cards are in positions 4–6.  
3. Apply the key-specific, distribution-dependent transformation:  
   - For each key (K1, K2, K3), use the corresponding position-based operation defined in the source skills (e.g., swaps, rotations, shifts).  

## Verification  
- Confirm the queue state after the transformation matches the expected outcome for the key and distribution type.  
- Ensure no assumptions are made about untested cases (e.g., K3’s behavior for SPLIT or BOTH_LEFT if not explicitly observed).  

## Constraints / Guardrails  
- Transformations are position-specific and vary per key and distribution type.  
- Avoid applying rules for untested cases (e.g., K1’s behavior for SPLIT if not documented).  
- Do not assume universal rules across all trajectories; rely on observed patterns.  

## Output  
A rearranged queue that reflects the key-specific, distribution-based transformation.
