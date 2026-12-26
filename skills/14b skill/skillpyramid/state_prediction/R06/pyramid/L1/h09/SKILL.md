---
name: state-prediction-r06-h09
description: |
  Skill for Instance H09
---

# Skill for Instance H09

## Purpose
Handle button press actions for track modifications based on inspection pair relationships and station connectivity states.

## When to Use
When executing button presses (K1, K2, K3) in a track map prediction task requiring relationship-based track edits.

## Inputs / Expected Context
- Current track map state
- Inspection pair assignments (AB, CD, BE)
- Relationship status between stations (direct, indirect, disconnected)

## Workflow
1. **K3 (BE):**  
   [reuse skill: k3-be-relationship-edit | when: K3 pressed | provides: BE track modification based on B-E relationship]  

2. **K2 (CD):**  
   - Step 5: Disconnected (CD absent) → Add DE (connected to D)  
   - Step 2: Indirect (C-D connected via A) → Remove AC (connected to C)  

3. **K1 (AB):**  
   - Step 3: Direct (AB present) → Remove AE (connected to A)  

## Verification
- K3 actions:  
  - Direct: BE track removed  
  - Indirect: BE track added  
  - Disconnected: Track connected to B/E removed  
- K2/K1 actions: Verify specific track modifications match step-defined outcomes  

## Constraints / Guardrails
- K3 behavior is strictly governed by the reused skill logic  
- K2/K1 actions retain original rules due to unresolved variability in connected track selection  
- Relationship status must be evaluated before button press  

## Output
- Modified track map reflecting button-press-induced changes based on inspection pair relationships
