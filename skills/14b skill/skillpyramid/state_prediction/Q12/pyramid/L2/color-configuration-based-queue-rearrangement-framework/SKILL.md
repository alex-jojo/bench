---
name: color-configuration-based-queue-rearrangement-framework
description: |
  High-level schema for color-specific queue rearrangement strategies
---

# Color-Configuration-Based Queue Rearrangement Framework  

## Purpose  
Define a generalized framework for executing key presses (K1, K2, K3) in queue manipulation tasks, where each key's action depends on the spatial configuration of its assigned color cards (B, G, R).  

## When to Use  
When executing a key press in a queue of six distinct cards (two per color) where the action depends on the relative positions of the key's assigned color cards (e.g., BOTH_LEFT, BOTH_RIGHT, SPLIT).  

## Inputs / Expected Context  
- Inspection color map: {"K1": "B", "K2": "G", "K3": "R"}  
- Queue of six distinct cards with two cards per color  
- Current positions of all cards in the queue  
- Predefined configuration-specific rules for each key-color pair  

## Workflow  
1. **Identify Target Cards**: For the pressed key, locate the two cards of its assigned color.  
2. **Classify Configuration**:  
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

---  

This abstract skill encapsulates the shared schema of all `state-prediction-q12-hXX` skills, which implement specific instances of this framework. Each lower-level skill corresponds to a unique configuration-color-key combination, while this abstract skill defines the overarching pattern.
