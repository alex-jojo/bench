---
name: hierarchical-card-rearrangement-framework
description: |
  Abstract framework for hierarchical card rearrangement based on key-specific color distribution patterns and modular application of lower-level transformation rules
---

# Hierarchical Card Rearrangement Framework  

## Purpose  
Provide a generalized framework for card rearrangement operations that dynamically selects and applies key-specific, distribution-dependent lower-level transformation rules based on the inspected color's spatial distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT).  

## When to Use  
When executing a key press (K1, K2, or K3) and the queue contains exactly two cards of the inspected color (G, B, or R) with a defined spatial distribution (BOTH_LEFT, SPLIT, BOTH_RIGHT).  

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
3. **Apply the key-specific, distribution-dependent transformation** by delegating to the corresponding lower-level skill:  
   - [reuse skill: state-prediction-q06-h01 | when: K1/BOTH_RIGHT | provides: left-half rotation]  
   - [reuse skill: state-prediction-q06-h02 | when: K2/BOTH_RIGHT | provides: right-half card relocation]  
   - [reuse skill: state-prediction-q06-h03 | when: K3/BOTH_RIGHT | provides: right-half reversal]  
   - [reuse skill: state-prediction-q06-h04 | when: K3/BOTH_LEFT | provides: left-right card swap]  
   - [reuse skill: state-prediction-q06-h05 | when: K2/BOTH_LEFT | provides: cross-half card relocation]  
   - [reuse skill: state-prediction-q06-h06 | when: K3/SPLIT | provides: right-half card consolidation]  

## Verification  
- Confirm the queue state after the transformation matches the expected outcome for the key and distribution type as defined in the corresponding lower-level skill.  
- Ensure no assumptions are made about untested cases (e.g., K1’s behavior for SPLIT or K3’s behavior for BOTH_LEFT if not explicitly observed in the source skills).  

## Constraints / Guardrails  
- Transformations are position-specific and vary per key and distribution type.  
- Avoid applying rules for untested cases (e.g., K1’s behavior for SPLIT if not documented in any source skill).  
- Do not assume universal rules across all trajectories; rely on observed patterns from the lower-level skills.  

## Output  
A rearranged queue that reflects the key-specific, distribution-based transformation as implemented in the corresponding lower-level skill.
