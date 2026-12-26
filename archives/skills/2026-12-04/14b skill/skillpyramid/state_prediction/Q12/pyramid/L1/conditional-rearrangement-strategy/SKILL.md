---
name: conditional-rearrangement-strategy
description: |
  Abstract schema for configuration-based key actions in queue manipulation tasks
---

# Conditional Rearrangement Strategy  

## Purpose  
Define a high-level framework for triggering queue rearrangements based on the spatial configuration of a key's assigned color cards.  

## When to Use  
When executing a key press (K1, K2, K3) in a queue where each color (B, G, R) has exactly two cards, and the action depends on the relative positions of those cards.  

## Inputs / Expected Context  
- Inspection color map: {"K1": "B", "K2": "G", "K3": "R"}  
- Queue of six distinct cards with two cards per color  
- Current positions of all cards in the queue  

## Workflow  
1. **Identify Target Cards**: For the pressed key, locate the two cards of its assigned color.  
2. **Determine Configuration**:  
   - **BOTH_LEFT**: Both cards in positions 1–3  
   - **BOTH_RIGHT**: Both cards in positions 4–6  
   - **SPLIT**: One card in 1–3, one card in 4–6  
3. **Apply Configuration-Specific Rule**: Execute the rearrangement defined for the key's color and configuration (e.g., swap positions, rotate halves, move cards).  
4. **Document Ambiguity**: If the configuration or rule is untested, record the unresolved case for further validation.  

## Verification  
- Confirm that the key's assigned color cards are correctly identified and their configuration classified.  
- Ensure the applied rearrangement aligns with observed rules for the specific configuration.  

## Constraints / Guardrails  
- Do not assume rules for untested configurations (e.g., K2 with split G cards if no evidence exists).  
- Avoid generalizing beyond the tested cases for each key-color pair.  

## Output  
A queue state resulting from the configuration-dependent rearrangement, with unresolved cases explicitly noted for future testing.
