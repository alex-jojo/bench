---
name: state-prediction-tk10-h14
description: |
  Provisional Skill for Valve Actions (Delegates to Shared Adjustment Logic)
---

# Provisional Skill for Valve Actions  

## Purpose  
Execute valve-specific water level adjustments for trajectory H14 by delegating core comparison logic to a shared skill.  

## When to Use  
When processing valve actions (V1, V2, or V3) for trajectory H14, specifically when the observed rules apply to the current tank levels.  

## Inputs / Expected Context  
- Current water levels of all four tanks [A, B, C, D]  
- The specific valve being opened (V1, V2, or V3)  

## Workflow  
1. Identify the valve being opened (V1, V2, or V3).  
2. [reuse skill: tank-comparison-level-adjustment | when: valve opened | provides: updated tank levels based on comparison]  
3. Apply the output of the shared skill to the current water levels.  
4. Return the resulting levels [A, B, C, D].  

## Verification  
- Confirm the shared skill correctly evaluates the comparison state (HIGH/EQUAL/LOW) for the valve's assigned tanks.  
- Ensure the shared skill applies adjustments matching the observed rules for H14 (e.g., V3 HIGH increases B, decreases C).  
- Verify no tank levels fall below zero after adjustments.  

## Constraints / Guardrails  
- Only applies to the observed cases in H14 (e.g., V1 LOW, V2 HIGH, V3 HIGH/EQUAL).  
- Unresolved cases (e.g., V1 HIGH, V2 LOW) require additional testing.  
- Delegation to the shared skill assumes its constraints (single active valve, simultaneous changes, zero clamping).  

## Output  
The updated water levels [A, B, C, D] after applying H14-specific adjustments via the shared comparison logic.
