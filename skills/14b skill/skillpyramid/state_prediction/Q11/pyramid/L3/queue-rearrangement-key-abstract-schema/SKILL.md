---
name: queue-rearrangement-key-abstract-schema
description: |
  High-level framework for deterministic queue transformations based on key-color-distribution triples
---

# Queue-Rearrangement Key Abstract Schema  

## Purpose  
Define a compositional framework for queue transformations where each key (K1, K2, K3) applies deterministic operations based on the spatial distribution (BOTH_LEFT, BOTH_RIGHT, SPLIT) of its target color's cards. This schema unifies the structure of all instance-specific skills (e.g., state-prediction-q11-hXX) without replacing their implementation details.  

## When to Use  
Apply when the queue contains six distinct cards with two of each color (R, G, B), and a key press is required to rearrange the queue according to the observed distribution of the key's target color. The schema is applicable to all instance-specific skills that implement this procedural framework.  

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
   - Each key has distinct rules for each distribution case (e.g., K1 may swap positions 2 ↔ 5 for BOTH_RIGHT, while K2 may rotate the queue for BOTH_RIGHT).  
   - Lower-level skills (e.g., state-prediction-q11-hXX) implement these rules for specific key-distribution combinations.  

## Verification  
Confirm that the action applied aligns with the predefined rule for the key and distribution as defined in the corresponding lower-level skill. For example, if K1 (R) has a rule for BOTH_RIGHT, verify that the observed queue transformation matches the rule from the relevant skill (e.g., state-prediction-q11-h01).  

## Constraints / Guardrails  
- Rules are specific to each key and distribution case.  
- Unobserved cases (e.g., untested distributions for a key) may have different behaviors and require further validation.  
- This schema does not replace or merge lower-level skills but serves as a guide for their implementation.  

## Output  
A generalized schema that enables the derivation of lower-level skills for specific key-color-distribution combinations, ensuring consistency across all instance-specific implementations.
