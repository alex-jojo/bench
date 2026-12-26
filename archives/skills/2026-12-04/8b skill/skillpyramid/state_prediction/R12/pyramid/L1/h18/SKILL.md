---
name: state-prediction-r12-h18
description: |
  Evaluates station relationships before button presses using track-relationship-checker
---

## Purpose
Assess station connectivity states (direct, indirect, disconnected) before button presses using the track-relationship-checker skill.

## When to Use  
- Before pressing K1 (AB) or K3 (BE) buttons  
- When determining pre-press relationship states for inspection pairs  

## Inputs / Expected Context  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "BE") for relationship evaluation  

## Workflow  
1. **Pre-Press Check**:  
   - [reuse skill: track-relationship-checker | when: "AB" | provides: "relationship state"] for K1  
   - [reuse skill: track-relationship-checker | when: "BE" | provides: "relationship state"] for K3  
   - Record initial relationship classification  

2. **Button Press**:  
   - Toggle track for inspection pair (add/remove track)  
   - Maintain all other tracks unchanged  

3. **Post-Press Check**:  
   - Re-evaluate relationship state using track-relationship-checker  
   - Compare pre-press and post-press classifications  

## Verification  
- Confirm pre-press classification matches track-relationship-checker output  
- Validate post-press classification reflects track toggle effects  

## Constraints / Guardrails  
- Requires accurate map state for reliable classification  
- Only supports inspection pairs defined in inspection_pairs  
- Does not handle untested interactions (e.g., K1 adding AE)  

## Output  
- Pre-press relationship state ("direct", "indirect", "disconnected")  
- Post-press relationship state after track toggle
