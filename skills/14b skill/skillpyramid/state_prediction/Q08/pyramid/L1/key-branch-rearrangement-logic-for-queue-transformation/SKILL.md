---
name: key-branch-rearrangement-logic-for-queue-transformation
description: |
  Abstract framework for deterministic queue transformations based on key-branch color configurations
---

# Key-Branch Rearrangement Logic for Queue Transformation  

## Purpose  
Define the system of deterministic rules where each key press (K1, K2, K3) applies position-specific transformations contingent on the spatial distribution of its assigned color (G, R, B) in the queue.  

## When to Use  
When executing key presses to transform the queue state based on the pre-defined spatial configuration of inspected colors (SPLIT, BOTH_LEFT, BOTH_RIGHT).  

## Inputs / Expected Context  
- Current queue state with six distinct cards  
- Inspection color map (K1: G, K2: R, K3: B)  
- Key press action (K1, K2, or K3)  

## Workflow  
1. Identify the target color for the pressed key (G for K1, R for K2, B for K3)  
2. Determine the spatial configuration of the target color cards:  
   - **SPLIT**: one card in positions 1-3, one in 4-6  
   - **BOTH_LEFT**: both cards in positions 1-3  
   - **BOTH_RIGHT**: both cards in positions 4-6  
3. Apply the pre-defined rearrangement rule specific to the key and configuration  
4. Generate the new queue state based on the rule's position mapping  

## Verification  
Confirm the queue state matches the expected transformation pattern for the given key and configuration branch.  

## Constraints / Guardrails  
- Rules are specific to each key-color pair and configuration branch  
- The same key-branch combination always applies the same rearrangement rule  
- Unobserved branches require additional validation before application  

## Output  
Transformed queue state following the deterministic rule for the executed key-branch configuration
