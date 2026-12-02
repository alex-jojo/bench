---
name: dependency-cu02-cu02-r05
description: |
  **Provisional Skill:**
---

A skill that delegates to a standardized installation sequence with dependency constraints to ensure proper component ordering for specific outputs.  

# Provisional Skill  

## Purpose  
Execute a dependency-constrained installation sequence for components requiring explicit prerequisite ordering.  

## When to Use  
When installing components with defined dependency chains, such as `runtime` before `glyph`.  

## Inputs / Expected Context  
- Starting stock with pre-installed components (e.g., `runtime_ready`)  
- Required output to achieve (e.g., `glyph_ready`)  
- Available outputs from previous installations  

## Workflow  
1. [reuse skill: installation-sequence-with-dependency-constraints | when: installing runtime and glyph | provides: dependency sequence with runtime before glyph]  
2. Submit installation when all required outputs are ready.  

## Verification  
- `runtime_ready` and `glyph_ready` must be present in available_outputs  
- Final output (`glyph_ready`) must be confirmed as ready  

## Constraints / Guardrails  
- Cannot install `glyph` without `runtime`  
- Cannot skip prerequisite steps in the sequence  
- Single-use installation prevents irreversible image voiding  

## Output  
A completed installation sequence with `runtime_ready` and `glyph_ready` produced in dependency order.
