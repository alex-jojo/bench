---
name: state-prediction-q08-h16
description: |
  Skill: Key-Specific Rearrangement Rules for Q08 Using Position Analysis
---

# Key-Specific Rearrangement Rules for Q08

## Purpose
Apply color-position-based transformations for specific keys (K2, K3) using shared position analysis logic.

## When to Use
- When executing actions for keys K2 (R) or K3 (B) in instance Q08
- After determining card positions via position analysis

## Inputs / Expected Context
- Current queue state (6-card sequence)
- Key identifier (K2 or K3) for color mapping
- Pre-determined position case (BOTH_LEFT/BOTH_RIGHT/SPLIT)

## Workflow
1. **Position Analysis**:  
   ```text
   [reuse skill: card-position-based-rearrangement | when: color-position-check | provides: card-position-analysis]
   ```  
   - Identify positions of target color cards (R for K2, B for K3)  
   - Determine case (BOTH_LEFT/BOTH_RIGHT/SPLIT)  

2. **Apply Key-Specific Transformations**:  
   - **For K3 (B)**:  
     - **BOTH_LEFT**: Move right B card to position 6  
     - **SPLIT**: Move right B card to position 2  
   - **For K2 (R)**:  
     - **SPLIT**: Move right R card left by one position  

## Verification
- Confirm position case matches analysis  
- Validate transformations follow key-specific rules  
- Ensure queue length remains 6 cards  

## Constraints / Guardrails
- Requires exact color-position cases (no ambiguous overlaps)  
- Only applies to K2 and K3; K1 rules remain unresolved  
- Cannot override higher-level transformation logic  

## Output
- Modified queue state after applying key-specific rearrangements
