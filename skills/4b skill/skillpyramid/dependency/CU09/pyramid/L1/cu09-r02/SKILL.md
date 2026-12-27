---
name: dependency-cu09-cu09-r02
description: |
  **Provisional Skill:**
---

The `install_export` action fails due to a missing prerequisite, even though `font_ready` and `glyph_ready` are available. The system rules out the possibility that `runtime_ready` (already present) or other installed components satisfy the prerequisite. The untested possibility is that `install_export` requires an implicit dependency (e.g., `font_ready` or `glyph_ready` being installed in a specific order), but the evidence confirms that these are installed. The failure is attributed to an unresolved system-level dependency, not a missing component.  

# Provisional Skill  

## Purpose
Implement a standardized sequence for installing components in a required order to ensure all prerequisites are met for a target output, avoiding failed installations due to unmet dependencies.

## When to Use
When a work order requires installing components in a specific dependency chain to achieve a required output, particularly when hidden prerequisites may cause failures.

## Inputs / Expected Context
- A target output that depends on a sequence of components
- The list of components required to be installed in order
- Available outputs from the current image

## Workflow
1. [reuse skill: sequential-component-installation | when: installing components in order | provides: sequential installation to meet dependencies]
   - Specify the required sequence: runtime → glyph → font → export
2. Verify the final component (`export_ready`) is ready
3. Submit the work order when all required outputs are achieved

## Verification
- All components in the sequence must be installed in the specified order
- The final component in the sequence must be ready
- The required output (`export_ready`) must be present in available_outputs

## Constraints / Guardrails
- Missing any component in the sequence voids the image
- Components must be installed in the exact order specified
- Install only missing components needed for the required output
- Submit only when all required outputs are ready

## Output
A successfully installed sequence of components that meets the required output dependencies
