---
name: valve-low-delta-v1-v2-v3
description: |
  Applies standardized delta vectors for V1, V2, and V3 when their respective comparison cases are LOW. This skill provides reusable delta patterns for all four tanks.
---

# Valve Low Delta Vectors

## Purpose  
Applies standardized delta vectors for V1, V2, and V3 when their respective comparison cases are LOW. These deltas are applied simultaneously to all four tanks.

## When to Use  
- When opening V1 with A < B (LOW)  
- When opening V2 with B < C (LOW)  
- When opening V3 with C < D (LOW)  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D]  
- Valve action (V1, V2, or V3)  
- Comparison case confirmed as LOW for the valve's connected tanks  

## Workflow  
1. **V1 (A-B) LOW**: Apply delta `[+1, 0, 0, 0]` to all tanks  
2. **V2 (B-C) LOW**: Apply delta `[-1, +1, 0, +1]` to all tanks  
3. **V3 (C-D) LOW**: Apply delta `[-1, 0, -1, 0]` to all tanks  
4. Clamp all values to ≥0 after applying deltas  

## Verification  
- Confirm deltas match observed examples in trajectory data  
- Ensure all four tanks receive the full delta vector simultaneously  

## Constraints / Guardrails  
- Only valid for LOW comparison cases  
- Deltas are fixed and do not vary with tank values  
- Non-connected tanks receive full delta vector  

## Output  
- Updated tank levels [A, B, C, D] after applying valve-specific LOW deltas

[reuse skill: valve-low-delta-v1-v2-v3 | when: LOW comparison | provides: delta vectors for V1, V2, V3]
