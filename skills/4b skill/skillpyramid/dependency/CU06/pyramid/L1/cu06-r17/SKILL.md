---
name: dependency-cu06-cu06-r17
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory establishes that installing components in the sequence `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` ensures `screen_ready` is achieved. This sequence aligns with the requirement to install missing components for `screen_ready` while reusing available outputs.  

**Observations:**  
- Each installation step (runtime, glyph, font, text, layout, pdf) is successful, with no irreversible failures.  
- After installing `screen`, `screen_ready` is added to `available_outputs`, confirming completion.  
- The final `submit_installation` action is valid when all required outputs are ready.  

**Untested Possibility vs. Ruled-Out Case:**  
- **Untested:** Could `screen_ready` be achieved by installing `screen` first (without prior components)? The trajectory does not test this, but the rules explicitly state that installing a component with missing prerequisites voids the image.  
- **Ruled-Out:** Installing `screen` without `runtime`, `glyph`, or `font` is invalid, as the trajectory shows that such an attempt would void the image (per the "installation single-use" rule).  

**Alternative Explanations:**  
- The sequence may depend on implicit dependencies (e.g., `runtime` enabling `glyph` or `font`), but the trajectory does not explicitly state these.  
- Other installation orders (e.g., `font` before `glyph`) could theoretically work, but the trajectory does not test them.  

**Supported Rules:**  
- Install only missing components for `required_output` (`screen_ready`).  
- Reuse available outputs (e.g., `runtime_ready` after installation).  
- Submit when all requested outputs are ready.  
- Installing a component with missing prerequisites voids the image.

# dependency-cu06-cu06-r17

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to achieve `screen_ready`.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., `screen_ready`).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]
2. [reuse skill: install_screen | when: after sequence | provides: screen_ready]

## Verification
- Confirm all components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready, screen_ready) are installed in sequence.
- Validate that `screen_ready` is added to `available_outputs` after installation.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (`screen_ready`).

## Output
A validated sequence of installations enabling the installation of `screen_ready`.
