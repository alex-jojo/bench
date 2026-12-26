---
name: color-rearrangement-key-schema
description: |
  Abstract schema for deterministic queue rearrangement based on key-specific color distributions
---

# Color-Rearrangement Key Schema  

## Purpose  
Define a reusable framework for queue rearrangement rules where each key (K1, K2, K3) applies deterministic operations based on the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of its target color's cards.  

## When to Use  
Apply when the queue contains six distinct cards with two of each color (R, G, B), and a key press is required to rearrange the queue according to the observed distribution of the key's target color.  

## Inputs / Expected Context  
- A queue of six cards with two cards of each color (R, G, B).  
- A key press (K1, K2, or K3) corresponding to a specific target color (R, G, B).  
- The spatial distribution of the target color's cards (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  

## Workflow  
1. **Identify the target color** based on the key pressed (K1 → R, K2 → G, K3 → B).  
2. **Determine the spatial distribution** of the two target color cards:  
   - **BOTH_LEFT**: Both cards in positions 1–3.  
   - **BOTH_RIGHT**: Both cards in positions 4–6.  
   - **SPLIT**: One card in positions 1–3, one in positions 4–6.  
3. **Apply the key-specific rule** for the identified distribution.  
   - Rules are context-dependent and consistent within the same key-case pair across trajectories.  

## Verification  
Confirm that the action applied matches the predefined rule for the key and distribution. For example, if K1 (R) has a rule for BOTH_RIGHT, verify that the observed queue transformation aligns with the rule.  

## Constraints / Guardrails  
- Rules are specific to each key and distribution case.  
- Unobserved cases (e.g., untested distributions for a key) may have different behaviors and require further validation.  
- The schema does not replace or merge lower-level skills but serves as a compositional guide for their implementation.  

## Output  
A generalized schema that enables the derivation of lower-level skills for specific key-color-distribution combinations.
