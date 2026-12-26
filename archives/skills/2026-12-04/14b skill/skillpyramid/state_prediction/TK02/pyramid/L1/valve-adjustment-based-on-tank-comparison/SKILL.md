---
name: valve-adjustment-based-on-tank-comparison
description: |
  Abstract skill encapsulating valve adjustment logic based on tank comparison states
---

# Valve Adjustment Based on Tank Comparison States

## Purpose
Define the general principle of modifying water levels in tanks by opening valves based on the comparison (LOW, EQUAL, HIGH) between the tanks connected to that valve.

## When to Use
When a specific valve (V1, V2, or V3) is opened, and the comparison state (LOW, EQUAL, HIGH) between its assigned tanks is determined.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D
- The specific valve to open (V1, V2, or V3)
- The comparison state (LOW, EQUAL, HIGH) between the valve's assigned tanks

## Workflow
1. Identify the valve to open (V1, V2, or V3) and its assigned tank pairs (V1: A-B, V2: B-C, V3: C-D).
2. Compare the levels of the assigned tanks to determine the state (LOW, EQUAL, HIGH).
3. Apply the predefined level adjustments based on the valve and comparison state (as defined in lower-level skills).
4. Ensure no tank level falls below zero after adjustments.

## Verification
Confirm that the resulting tank levels match the expected changes for the valve's comparison state, as defined in the specific lower-level skills.

## Constraints / Guardrails
- Only the specified valve opens exactly once per action.
- Tank levels cannot be negative; set to zero if adjustments would otherwise cause them to drop below zero.
- Lower-level skills must define specific adjustments for each valve-comparison pair.

## Output
A new state of tank levels [A', B', C', D'] after applying the valve adjustment based on the comparison state of its assigned tanks.
