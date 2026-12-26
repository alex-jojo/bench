---
name: dependency-cu06-cu06-r14
description: |
  **Skill Output:**
---

**Skill Output:**  
The trajectory demonstrates that the `install_print` action failed due to a missing prerequisite, indicating that the **Print component requires the Layout component** to be installed first. The evidence rules out the possibility of installing Print independently, as the system voided the attempt when Layout was not present.  

**Observed Conditions:**  
- The required output `print_ready` was not achieved because the `install_print` action was voided.  
- The available outputs after step 4 included `font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, and `text_ready`, but not `layout_ready` or `print_ready`.  
- The failure occurred when `install_print` was attempted, confirming that **Layout is a required prerequisite** for Print.  

**Untested Possibility vs. Evidence:**  
- **Untested:** The system might allow `install_print` without `layout_ready` if dependencies are not explicitly defined.  
- **Evidence Rules Out:** The trajectory explicitly voids `install_print` when `layout_ready` is missing, establishing that **Layout is a required prerequisite** for Print.  

**Alternative Explanations:**  
- The failure could be due to a misconfiguration in the system, but the trajectory’s consistent voiding of `install_print` without Layout strongly supports the dependency rule.  
- The user’s steps omitted `install_layout`, which is necessary for `print_ready` to be achieved.  

**Supported Rule:**  
Install `layout_ready` before `print_ready` to ensure the Print component is valid.

# Prerequisite Installation Sequence

## Purpose
A reusable atomic skill defining the mandatory installation order of components (runtime, glyph, font, text, layout, pdf) required to validate higher-level components like export_ready and pdf_ready.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., export_ready, pdf_ready, print_ready, raster_ready).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes runtime_ready (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: before installing print_ready | provides: layout_ready]
2. [reuse skill: install_print | when: after layout_ready | provides: print_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that higher-level components (e.g., export_ready) can be installed successfully after this sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (export_ready, pdf_ready, etc.).

## Output
A validated sequence of installations enabling the installation of dependent components like export_ready and pdf_ready.
