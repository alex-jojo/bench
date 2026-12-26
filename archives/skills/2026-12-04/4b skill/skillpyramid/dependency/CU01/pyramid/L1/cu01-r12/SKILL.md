---
name: dependency-cu01-cu01-r12
description: |
  **Skill Output:**
---

The trajectory demonstrates that installing the `preview_ready` component requires unmet prerequisites, as evidenced by the `candidate_void` outcome when `install_preview` was attempted. The available outputs after step 3 (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`) do not include `preview_ready`, and the failure reason explicitly states a missing prerequisite.  

**Rules Established:**  
1. **Dependency Requirement:** Installing `preview_ready` necessitates additional components beyond those explicitly listed in the starting stock or previously installed (e.g., `layout_ready` or `pdf_ready`, though not observed here).  
2. **Single-Use Installation:** Attempting to install a component when prerequisites are unmet voids the image and ends the order, even if the component is not already ready.  

**Unresolved Cases:**  
- The specific prerequisite(s) required for `preview_ready` remain unidentified in this instance.  
- Whether `preview_ready` can be achieved through alternative pathways (e.g., reordering independent installations) is untested.  

**Provisional Skill:**  
Install `preview_ready` only after all required prerequisites (e.g., `layout_ready`, `pdf_ready`, or other unobserved components) are explicitly installed, as unmet dependencies will void the image and terminate the order.

# Component Installation with Prerequisite Sequence

## Purpose
Delegate installation of `preview_ready` to a reusable sequence that ensures all prerequisite components are installed in the correct order to avoid voiding the image.

## When to Use
When installing `preview_ready` after completing a prerequisite installation sequence for its dependencies.

## Inputs / Expected Context
- Available outputs from starting_stock
- Work units available for installation
- Required output to achieve (e.g., `preview_ready`)
- [reuse skill: installation-sequence-core | when: prerequisite installation sequence | provides: runtime → glyph → font → text → layout → pdf installation]

## Workflow
1. [reuse skill: installation-sequence-core | when: prerequisite installation sequence | provides: runtime → glyph → font → text → layout → pdf installation]
2. Install `preview_ready` after all components in the sequence are confirmed as ready
3. Submit installation when `preview_ready` is present in available_outputs

## Verification
- All components in the sequence must be installed in order
- `preview_ready` must be present in available_outputs
- No missing prerequisites during installation
- The `installation-sequence-core` must complete successfully before attempting `install_preview`

## Constraints / Guardrails
- Components must be installed in the specified sequence
- Installing a component already ready or with missing prerequisites voids the image
- Submit only when all requested outputs are ready
- Single-use installation: reinstalling a component voids the image
- The `installation-sequence-core` must be fully executed before proceeding

## Output
Installation of `preview_ready` after completing the prerequisite sequence, ensuring no voiding of the image due to unmet dependencies
