---
name: key-driven-color-configuration-rearrangement
description: |
  Abstract procedural framework for card rearrangement based on key inspection and color spatial configuration
---

# Key-Driven Color Configuration Rearrangement  

## Purpose  
Define the general workflow for rearranging cards using key-specific rules triggered by the spatial configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT) of the inspected color's cards.  

## When to Use  
When executing card rearrangement tasks that require:  
1. Selecting a key (K1/K2/K3) to inspect a specific color (G/B/R)  
2. Detecting the spatial configuration of that color's two cards  
3. Applying a transformation rule specific to the key and configuration  

## Inputs / Expected Context  
- Inspection key (K1, K2, K3) with associated color (G, B, R)  
- Current queue state with six distinct cards (two of each color)  
- Card color distribution (two cards per color)  

## Workflow  
1. **Color Inspection**: Use the assigned key to identify the target color (G/B/R)  
2. **Configuration Detection**: Determine if the two cards of the inspected color are:  
   - BOTH_LEFT (positions 1-3)  
   - BOTH_RIGHT (positions 4-6)  
   - SPLIT (one in each half)  
3. **Rule Application**: Execute the position-specific transformation defined for the key and detected configuration (varies per implementation)  

## Verification  
Confirm that:  
- The correct configuration was detected  
- The corresponding key-specific transformation was applied  
- The resulting queue state matches the expected pattern for that key/configuration pair  

## Constraints / Guardrails  
- Configuration detection must be accurate to ensure correct rule application  
- Transformation rules are key- and configuration-specific (not universally applicable)  
- Same key/configuration pair must use consistent transformation rules across instances  

## Output  
A rearranged queue state following the key-specific transformation rules for the detected color configuration.
