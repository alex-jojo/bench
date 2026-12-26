---
name: dependency-cu06-cu06-r12
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory demonstrates that installing the `preview_ready` component failed due to a missing prerequisite, as indicated by the `missing_processing_prerequisite` error. The observations confirm that `preview_ready` could not be installed in step 4, despite prior installations of `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready`.  

**Established Conditions:**  
- The `preview_ready` component requires at least one additional prerequisite (not explicitly listed in available_outputs) to be installed before it can be successfully installed.  
- The `install_preview` tool is supplier-locked and cannot be reattempted after a `candidate_void` due to the single-use rule.  

**Untested Possibility vs. Ruled-Out Explanation:**  
- **Untested possibility:** The missing prerequisite for `preview_ready` could be a component like `layout_ready` or `pdf_ready`, which were not installed in this trajectory.  
- **Ruled-out explanation:** The failure is not due to insufficient work units (units remained at 7) or invalid action formatting, as the error explicitly states a prerequisite issue.  

**Alternative Explanations:**  
- The prerequisite for `preview_ready` might be a dependency not explicitly documented in the tool descriptions.  
- The failure could result from a system-level constraint (e.g., ordering of installations) rather than a missing component.  

**Supported Rule:**  
- **Single-use installation:** Installing a component (e.g., `preview_ready`) after a prerequisite failure voids the image and ends the order.  
- **Prerequisite dependency:** `preview_ready` cannot be installed without fulfilling all required dependencies, even if those dependencies are already present in the starting stock.  

**Unresolved Case:**  
The specific prerequisite for `preview_ready` remains unidentified, as no tool in the `available_outputs` list (e.g., `layout_ready`, `pdf_ready`) was installed in this trajectory.

# Prerequisite Installation Sequence

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate higher-level components like export_ready and pdf_ready.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., export_ready, pdf_ready, print_ready, raster_ready).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: installing preview_ready | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]
2. [reuse skill: install_preview | when: after sequence | provides: preview_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that higher-level components (e.g., export_ready) can be installed successfully after this sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (export_ready, pdf_ready, etc.).

## Output
A validated sequence of installations enabling the installation of dependent components like export_ready and pdf_ready.
