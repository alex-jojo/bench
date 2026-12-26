---
name: dependency-cu02-cu02-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The installation of `preview_ready` requires the `layout_ready` component to be installed first. Observations from the trajectory confirm that attempting to install `preview_ready` without `layout_ready` resulted in a `missing_processing_prerequisite` failure.  

**Established Conditions:**  
- The `preview_ready` installation failed due to a missing prerequisite (`layout_ready` not being installed).  
- `runtime_ready` was pre-installed, but other components (e.g., `layout_ready`) were not required for the initial `starting_stock`.  
- Installing `glyph_ready`, `font_ready`, and `text_ready` did not resolve the dependency for `preview_ready`.  

**Untested Possibility vs. Evidence:**  
- **Untested:** Whether `preview_ready` could depend on non-`layout_ready` components (e.g., `text_ready` or `glyph_ready`).  
- **Evidence Rules Out:** The failure explicitly attributes the issue to a missing prerequisite, not an invalid action or resource constraint.  

**Alternative Explanations:**  
- The `candidate_void` status might have been triggered by a system rule unrelated to `layout_ready` (e.g., a work-unit limit or tool-specific constraint).  
- The `preview_ready` dependency could involve indirect prerequisites not explicitly listed in the tools or instructions.  

**Resolution Path:**  
Install `layout_ready` before attempting `preview_ready` to satisfy the prerequisite.

# Provisional Skill: Preview Installation with Dependency Constraints

## Purpose
A reusable pattern for installing `preview_ready` by ensuring its prerequisite `layout_ready` is installed first through a dependency-ordered sequence.

## When to Use
When a work order requires installing `preview_ready` with the explicit prerequisite that `layout_ready` must be installed first.

## Inputs / Expected Context
- Starting stock with pre-installed components (e.g., `runtime_ready`)
- Required output to achieve (`preview_ready`)
- Available outputs from previous installations

## Workflow
[reuse skill: installation-sequence-with-dependency-constraints | when: installing preview_ready | provides: dependency-ordered installation sequence]

## Verification
- `layout_ready` must be installed before `preview_ready`
- `preview_ready` must be present in available_outputs after installation
- No component installed without its prerequisite

## Constraints / Guardrails
- Must install `layout_ready` before `preview_ready`
- Cannot install `preview_ready` if `layout_ready` is not ready
- Single-use installation prevents irreversible image voiding

## Output
A completed installation of `preview_ready` with `layout_ready` installed first, producing the specified output.
