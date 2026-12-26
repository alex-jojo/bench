---
name: state-prediction-tk08-h01
description: |
  Valve actions based on comparison logic and assignment rules
---

# Valve Actions Based on Comparison and Assignment

## Purpose
Apply specific water level changes to tanks based on valve actions and comparison states determined by shared logic

## When to Use
When executing valve operations (V1, V2, or V3) after determining the comparison state of connected tanks

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened
- Comparison state (HIGH, LOW, EQUAL) for the valve's connected tanks

## Workflow
1. [reuse skill: valve-comparison-logic | when: before opening valve | provides: comparison state]
2. Execute valve action based on comparison state:
   - **V1** (A/B):
     - **LOW (A < B)**: Decrease B by 1, increase D by 1. *(H01 Step 1)*
     - **EQUAL (A = B)**: Increase A by 1, decrease B by 1, decrease C by 1. *(H01 Step 2)*
     - **HIGH (A > B)**: Increase B by 1. *(H01 Step 3)*
   - **V2** (B/C):
     - **HIGH (B > C)**: Increase B by 1, decrease C by 1, decrease A by 1. *(H01 Step 5)*
   - **V3** (C/D):
     - **LOW (C < D)**: Decrease C by 1, increase D by 1, decrease A by 1. *(H01 Step 4)*

## Verification
Confirm that:
- Valve-comparison-logic correctly identifies the comparison state before action
- All specified level changes are applied simultaneously
- Negative levels are clamped to zero

## Constraints / Guardrails
- Only applies to observed comparison states in H01
- Unresolved cases (V2 LOW, V3 HIGH) require additional validation
- Changes to A/B/C/D must be applied atomically

## Output
Updated water levels [A, B, C, D] after valve action execution
