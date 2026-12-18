---
name: hierarchical-card-rearrangement-color-position
description: |
  Abstract framework for applying color-based card swaps based on positional groupings (BOTH_LEFT/BOTH_RIGHT/SPLIT) for keys K1-K3
---

# Hierarchical Card Rearrangement via Color-Position Mapping

## Purpose
Provides a generalized schema for applying color-aware card swaps based on positional groupings (left, right, split) for keys K1 (Blue), K2 (Green), and K3 (Red). This abstract skill decomposes the task into three core phases: color grouping detection, position-based transformation, and state consistency maintenance.

## When to Use
- When the task requires rearranging six distinct cards based on color-position relationships
- When the same key and case (BOTH_LEFT/BOTH_RIGHT/SPLIT) must apply consistent transformation rules
- When the goal is to achieve a target state within a limited action budget

## Inputs / Expected Context
- A queue of six distinct cards with positional indices 1-6
- Inspection colors mapping: K1→Blue, K2→Green, K3→Red
- Current state of the queue (card IDs and positions)
- Target state definition (optional for verification)

## Workflow
1. **Color Grouping Detection**  
   - Identify the two cards of the target color (based on the chosen key)  
   - Determine their positional grouping:  
     - BOTH_LEFT: Both cards in positions 1-3  
     - BOTH_RIGHT: Both cards in positions 4-6  
     - SPLIT: One card in 1-3, one in 4-6  

2. **Position-Based Transformation**  
   - Apply the predefined transformation rule for the detected grouping:  
     - BOTH_LEFT: Swap with cards in the right half (positions 4-6)  
     - BOTH_RIGHT: Swap with cards in the left half (positions 1-3)  
     - SPLIT: Swap with cards in the same positions (e.g., red cards in positions 3 and 6 swap with green cards in positions 4 and 5)  

3. **State Consistency Maintenance**  
   - Ensure the queue maintains its six-card structure after each transformation  
   - Track action count and verify progress toward the target state  

## Verification
- Confirm the queue state matches the target state (reward=1)  
- Validate that each transformation follows the defined rules for the key and grouping  
- Ensure the action count remains within the budget  

## Constraints / Guardrails
- The same key and grouping always apply the same transformation rule  
- Card IDs are immutable; only positional swaps are allowed  
- Actions that leave the queue unchanged still consume one action  
- Unresolved cases (e.g., K1 BOTH_RIGHT) must be handled by lower-level skills  

## Output
- Modified queue state after applying the transformation  
- Action count update  
- Boolean flag indicating target state achievement (reward=1)
