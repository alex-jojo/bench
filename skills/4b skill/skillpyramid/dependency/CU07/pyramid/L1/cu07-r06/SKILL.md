---
name: dependency-cu07-cu07-r06
description: |
  **Provisional Skill:**
---

The installation of the `preview_ready` component in the trajectory failed due to a missing prerequisite, as evidenced by the `candidate_void` status and the `missing_processing_prerequisite` reason. This establishes that installing `preview_ready` requires an unobserved dependency not present in the available_outputs at the time of the attempt.  

**Observed Conditions:**  
- `glyph_ready` was successfully installed and confirmed in `available_outputs` after step 3.  
- `preview_ready` installation failed in step 5, with no subsequent outputs added to `available_outputs`.  
- The `runtime_ready` component was pre-existing and remained in `available_outputs` throughout.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Ruled Out:** The failure to install `preview_ready` was not due to a missing component in `starting_stock` (e.g., `runtime_ready` was already present).  
- **Untested:** Whether `preview_ready` depends on an intermediate output (e.g., `layout_ready` or `text_ready`) that was not explicitly checked during installation, despite being present in `available_outputs` prior to the failed attempt.  

**Alternative Explanations:**  
- The prerequisite for `preview_ready` could be a non-output resource (e.g., a work unit or tool-specific condition) not tracked in `available_outputs`.  
- The failure might result from a tool-specific error unrelated to dependencies, though the `missing_processing_prerequisite` message suggests a dependency issue.  

**Applicability:**  
This skill applies to work orders where installing a component fails with a `candidate_void` status, requiring investigation into unobserved dependencies or resource constraints.

# Sequential Component Installation (Reused)

## Purpose
A reusable pattern for installing components in a specific sequence to satisfy required outputs.

## When to Use
When a work order requires installing components in a predefined order to achieve a required output.

## Inputs / Expected Context
- Starting_stock with pre-supplied components
- Available_outputs list
- Required_output to achieve

## Workflow
1. [reuse skill: sequential-component-installation | when: installing components in order | provides: sequential installation of runtime → glyph → font → text → layout → raster → pdf]
2. Submit_installation after all components are ready

## Verification
Check that all components (runtime, glyph, font, text, layout, raster, pdf) are installed in order and required_output is achieved.

## Constraints / Guardrails
- Must install components in exact sequence
- Installing a component before its prerequisite voids the image
- Submit only when all required outputs are ready

## Output
Components installed in sequence to achieve required_output
