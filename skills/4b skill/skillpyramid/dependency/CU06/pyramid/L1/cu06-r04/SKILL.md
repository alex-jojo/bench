---
name: dependency-cu06-cu06-r04
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The trajectory confirms that installing `install_pdf` failed due to a missing prerequisite, despite `font_ready` being successfully achieved. The observed steps establish that `font_ready` is achievable independently (confirmed by step 2). However, the failure to install `pdf` (due to an unlisted prerequisite) highlights an untested possibility: **whether `pdf_ready` requires a dependency not explicitly documented in the tool descriptions**.  

**Evidence rules out:**  
- `font_ready` is achievable independently (confirmed by step 2).  
- `pdf_ready` cannot be installed without a prerequisite (step 4 fails with `missing_processing_prerequisite`).  

**Unresolved case:**  
The failure to install `pdf` may stem from an undocumented dependency, but the task’s success (achieved `font_ready`) is not contingent on `pdf`. This leaves open the question of whether `pdf`’s installation requires a prerequisite not specified in the tool metadata.  

**Supported rules:**  
- Install only missing components needed for `required_output` (here, `font_ready`).  
- Installation of a component already ready or with missing prerequisites voids the image.  
- `submit_installation` is valid only when all requested outputs (e.g., `font_ready`) are ready.

# Dependency-CU06-CU06-R04

## Purpose
A provisional skill that leverages a shared installation sequence to validate prerequisites before attempting to install `pdf_ready`.

## When to Use
When installing components that depend on a validated sequence of prerequisite installations (e.g., `pdf_ready`).

## Inputs / Expected Context
- No direct inputs; relies on system state and installation tools.
- Starting stock includes `runtime_ready` (as per common instructions).

## Workflow
1. [reuse skill: prerequisite-installation-sequence | when: initial setup | provides: runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready]
2. [reuse skill: install_font | when: after sequence | provides: font_ready]
3. [reuse skill: install_pdf | when: after font | provides: pdf_ready]

## Verification
- Confirm all six components (runtime_ready, glyph_ready, font_ready, text_ready, layout_ready, pdf_ready) are installed in sequence.
- Validate that `pdf_ready` can be installed successfully after the sequence.

## Constraints / Guardrails
- Must be executed in strict order; skipping any step voids the image.
- Single-use installations; reinstallation of already ready components is invalid.
- Cannot be used independently of the components it prepares for (e.g., `pdf_ready`).

## Output
A validated sequence of installations enabling the installation of dependent components like `pdf_ready`.
