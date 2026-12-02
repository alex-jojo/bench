---
name: dependency-cu06-cu06-r11
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that installing components in the order `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and `install_pdf` successfully achieves `preview_ready` when no initial outputs are available. This sequence aligns with the rule that independent installations may be reordered, and the required output is met via the `install_preview` tool.  

**Observed Conditions:**  
- All components (runtime, glyph, font, text, layout, pdf) are installed sequentially, each time ensuring the prerequisite (component readiness) is met.  
- `preview_ready` is achieved after the final installation, validated by the `submit_installation` step.  

**Un-tested Possibility vs. Ruled-Out Case:**  
- **Un-tested:** Installing `install_preview` before `install_runtime` or other components might also work, as the rules permit reordering of independent installations.  
- **Ruled-Out:** Installing a component already in `available_outputs` (e.g., `runtime_ready` before `install_runtime`) would void the image, but this did not occur in the trajectory.  

**Alternative Explanations:**  
- The success depends on the specific order of installations, not inherent component dependencies.  
- The `submit_installation` step is valid only when all required outputs (e.g., `preview_ready`) are confirmed, which was met in this case.  

**Applicability:**  
This skill applies to work orders requiring `preview_ready` with no initial outputs, leveraging the allowed reordering of independent installations.

# Prerequisite Installation Sequence

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate higher-level components like export_ready and pdf_ready.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., export_ready, pdf_ready, print_ready, raster_ready).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: sequence of runtime, glyph, font, text, layout, pdf]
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
