---
name: valve-action-abstract-pattern-based-on-comparison-cases
description: |
  Abstract framework for predicting tank level changes using valve-specific delta rules based on tank comparisons
---

# Valve Action Abstract Pattern Based on Comparison Cases

## Purpose
Define a generalized procedural schema for predicting tank level changes when a valve is opened, based on the relative levels of its assigned tanks and predefined delta vectors for comparison cases (HIGH, LOW, EQUAL).

## When to Use
When predicting the outcome of opening a specific valve (V1, V2, or V3) in a four-tank system, where the valve's effect depends on the relative levels of its assigned tanks and predefined delta rules for comparison cases.

## Inputs / Expected Context
- Current tank levels [A, B, C, D]  
- The specific valve to open (V1, V2, or V3)  
- Predefined delta vectors for the valve’s comparison cases (HIGH, LOW, EQUAL)  

## Workflow
1. **Identify the valve** and its assigned tanks:  
   - V1: A and B  
   - V2: B and C  
   - V3: C and D  
2. **Determine the comparison case** for the assigned tanks:  
   - HIGH: left level > right level  
   - EQUAL: left level = right level  
   - LOW: left level < right level  
3. **Apply the valve-specific delta vector** corresponding to the identified comparison case.  
4. **Clamp all tank levels to ≥0** after applying the delta vector.  

## Verification
- Confirm the valve matches the assigned tanks and comparison case.  
- Validate that the applied delta vector aligns with the valve’s predefined rules for the case.  
- Ensure no tank level falls below zero after clamping.  

## Constraints / Guardrails
- Only the specified valve is opened; others remain inactive.  
- Changes to all four tanks are applied simultaneously.  
- Delta vectors are valve-specific and depend on the comparison case (HIGH, LOW, EQUAL).  

## Output
A predicted state [A', B', C', D'] after opening the specified valve, based on the comparison case and predefined delta vector.
