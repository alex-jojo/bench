---
name: key-distribution-based-card-rearrangement
description: |
  Abstract hierarchical skill for card rearrangement based on key-specific, color-distribution-dependent transformations
---

# Key-Distribution-Based Card Rearrangement  

## Purpose  
Define a generalized framework for card rearrangement operations that depend on the pressed key (K1, K2, K3), the inspected color (G, B, R), and the spatial distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the two cards of that color in the queue.  

## When to Use  
When executing a key press (K1, K2, or K3) and the queue contains exactly two cards of the inspected color, with their positions falling into one of the three distribution categories (BOTH_LEFT, SPLIT, BOTH_RIGHT).  

## Inputs / Expected Context  
- A queue of six distinct cards with two cards of the inspected color (G, B, or R).  
- The key pressed (K1, K2, or K3) determines the inspected color (G, B, R).  
- The distribution of the two inspected-color cards (BOTH_LEFT, SPLIT, BOTH_RIGHT).  

## Workflow  
1. **Identify the inspected color** based on the pressed key (K1 → G, K2 → B, K3 → R).  
2. **Determine the distribution** of the two inspected-color cards:  
   - **BOTH_LEFT**: Both cards are in positions 1–3.  
   - **SPLIT**: One card in positions 1–3, the other in positions 4–6.  
   - **BOTH_RIGHT**: Both cards are in positions 4–6.  
3. **Apply the key-specific, distribution-dependent transformation** using the corresponding lower-level skill (e.g., `state-prediction-q06-h01` for K1/BOTH_RIGHT, `state-prediction-q06-h15` for K3/BOTH_LEFT).  

## Verification  
- Confirm the queue state after the transformation matches the expected outcome for the key and distribution type as defined in the corresponding lower-level skill.  
- Ensure no assumptions are made about untested cases (e.g., K3’s behavior for SPLIT or BOTH_LEFT if not explicitly observed in the source skills).  

## Constraints / Guardrails  
- Transformations are position-specific and vary per key and distribution type.  
- Avoid applying rules for untested cases (e.g., K1’s behavior for SPLIT if not documented in any source skill).  
- Do not assume universal rules across all trajectories; rely on observed patterns from the lower-level skills.  

## Output  
A rearranged queue that reflects the key-specific, distribution-based transformation as implemented in the corresponding lower-level skill.
