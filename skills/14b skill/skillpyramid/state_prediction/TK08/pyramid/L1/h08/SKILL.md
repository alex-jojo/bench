---
name: state-prediction-tk08-h08
description: |
  Skill: Valve Effect Patterns from Trajectory H08 (with comparison logic reuse)
---

# Valve Effect Patterns from Trajectory H08

## Purpose
Apply specific water level changes to tanks based on valve actions and tank comparisons

## When to Use
When executing valve actions (V1, V2, V3) and needing to apply the observed effect patterns from Trajectory H08

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. Use [reuse skill: valve-comparison-logic | when: valve opened | provides: comparison state (HIGH, LOW, EQUAL)] to determine the state of the connected tanks for the target valve
2. Apply the following changes based on the comparison state:
   - **V1 (A-B):**
     - **LOW (A < B):** B-1, D+1 (others unchanged)  
       *Observed in steps 1, 2.*
     - **EQUAL (A = B):** A+1, B-1, C-1 (others unchanged)  
       *Observed in step 5.*
     - **HIGH (A > B):** B+1 (others unchanged)  
       *Observed in step 7.*
   - **V2 (B-C):**
     - **LOW (B < C):** B-1 (others unchanged)  
       *Observed in steps 3, 4.*
   - **V3 (C-D):**
     - **HIGH (C > D):** A-1, D-1 (others unchanged)  
       *Observed in step 6.*

## Verification
Confirm that:
- The comparison state is correctly obtained via reuse reference
- The observed effect patterns are applied accurately
- Unresolved cases are acknowledged and not assumed

## Constraints / Guardrails
- Only applies to the specific tank pairs assigned to each valve
- Untested scenarios (e.g., V2 when B ≥ C) remain unresolved
- Changes must be applied simultaneously as per the observed patterns

## Output
Updated water levels [A, B, C, D] after applying the valve action effects
