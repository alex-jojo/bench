---
name: dependency-cu03-cu03-r16
description: |
  **Provisional Skill:** Manages installation of components in sequence with prerequisite validation to achieve `raster_ready` via reuse of shared validation sequence.
---

# Provisional Skill  

## Purpose  
Ensures components are installed in sequence with prerequisite validation to achieve `raster_ready`, leveraging a shared validation sequence mechanism.

## When to Use  
When `raster_ready` is the required output and components must be installed in a validated sequence.

## Inputs / Expected Context  
- Required output: `raster_ready`  
- Components to install in sequence: `install_raster` (required), `install_preview` (optional but invalidates order if unmet prerequisites)  
- Available outputs: `available_outputs`  

## Workflow  
1. **Prerequisite Check**: Verify `install_raster` is installed and `raster_ready` is confirmed.  
2. **Install Component**: Execute `install_raster` to achieve `raster_ready`.  
3. **Reuse Sequence Validation**:  
   [reuse skill: installation-sequence-with-prereq-validation | when: raster_ready | provides: installation sequence with prerequisite validation]  
4. **Update Outputs**: Add `raster_ready` to `available_outputs`.  
5. **Final Submission**: Submit when `raster_ready` is confirmed and no irreversible failures occurred.  

## Verification  
- Check `available_outputs` includes `raster_ready` and no invalid actions (e.g., `install_preview`).  
- Confirm `installation-sequence-with-prereq-validation` validated prerequisites before finalizing `raster_ready`.  

## Constraints / Guardrails  
- Install only `install_raster` for `raster_ready`.  
- Any non-required installations (e.g., `install_preview`) void the order if prerequisites are unmet.  
- Work order ends immediately upon irreversible failure (e.g., `candidate_void`).  

## Output  
`raster_ready` is achieved through validated installation sequence, with no invalid actions triggering failure.
