---
name: state-prediction-tk04-h07
description: |
  Provisional Skill for Valve Actions using Tank Comparison Logic
---

# Provisional Skill for Valve Actions

## Purpose
Apply valve-specific water level changes based on observed patterns from trajectory H07, delegating tank comparisons to a shared operation.

## When to Use
When executing valve actions (V1, V2, or V3) with known effects from trajectory H07, where tank comparisons determine the outcome.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison-based level changes]
2. For resolved cases from trajectory H07:
   - **V2 (B-C):** 
     - HIGH → B-1, C+1
     - EQUAL → B+1, C+1
   - **V1 (A-B):** 
     - HIGH → A+1, C-1, D+1
   - **V3 (C-D):** 
     - HIGH → B-1, D+1
3. Clamp any negative levels to 0

## Verification
Confirm that the shared comparison logic produces changes matching the resolved cases from trajectory H07.

## Constraints / Guardrails
- Only applies to valve actions with documented patterns from H07
- Unresolved cases (LOW states, V1/V3 EQUAL) require further testing
- Shared skill must be updated if new patterns are discovered

## Output
Modified water levels [A', B', C', D'] after applying trajectory H07 rules for resolved cases
