---
name: dependency-cu10-cu10-r04
description: |
  Provisional Skill: Font Installation Dependency and Task Failure Analysis
---

### Provisional Skill: Font Installation Dependency and Task Failure Analysis

**Supported Rules:**  
1. **Font Installation Success:** Install `Font` component (`install_font`) produces `font_ready` if prerequisites are met.  
2. **Independent Installations:** Components like `Glyph` (`install_glyph`) or `Text` (`install_text`) can be installed independently if their outputs (`glyph_ready`, `text_ready`) are not required for the task.  
3. **Task Failure from Unrelated Prerequisites:** A failed installation (e.g., `install_pdf`) does not invalidate previously completed outputs (e.g., `font_ready`) but may trigger task termination if the failed action is incorrectly flagged as a prerequisite for the target output.  

**Applicability:**  
- Applies when the target output (e.g., `font_ready`) is achieved but subsequent actions (e.g., `install_pdf`) fail due to unrelated prerequisites.  
- Valid if the task’s required_output is met before the failure occurs.  

**Unresolved Cases:**  
- **Untested Possibility:** The failure of `install_pdf` might depend on hidden prerequisites (e.g., missing `layout_ready` or `raster_ready`) not explicitly documented in the rules.  
- **Evidence Rules Out:** The task failure is not caused by the `Font` installation itself but by an external dependency in a subsequent step.  

**Preserved Alternatives:**  
- The `PDF` installation failure could stem from a separate, unobserved prerequisite.  
- The task might have ended prematurely due to a system error unrelated to the `Font` component.  

**Observations:**  
- `font_ready` was successfully produced via `install_font` (Step 2).  
- `install_pdf` failed in Step 4 with `missing_processing_prerequisite`, but the task’s required_output was already fulfilled.  
- The failure does not invalidate the `Font` installation but highlights a potential gap in dependency tracking for unrelated components.

## Workflow
1. [reuse skill: install-runtime | when: runtime_ready required | provides: runtime_ready]  
2. Call `install_font` to install the Font component, producing `font_ready` if prerequisites are met.  
3. Confirm `font_ready` is added to available_outputs.  

## Verification
Check that `runtime_ready` and `font_ready` appear in `available_outputs` after installation.  

## Constraints / Guardrails
- Single-use: Installing `runtime` with missing prerequisites voids the image.  
- No work units consumed during installation.  
- Ensure `runtime_ready` is installed before attempting `font_ready`.
