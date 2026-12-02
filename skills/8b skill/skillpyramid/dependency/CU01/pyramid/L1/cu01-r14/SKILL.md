---
name: dependency-cu01-cu01-r14
description: |
  Skill: Targeted Component Installation for Print Readiness with Runtime Prerequisite
---

### Skill: Targeted Component Installation for Print Readiness with Runtime Prerequisite  
**Supported Rules:**  
- Install only components required for the target output (`print_ready`).  
- Avoid installing unrelated components (e.g., `install_export`) unless explicitly needed.  
- Verify prerequisites for each installation step using `inspect` before proceeding.  

**Applicability:**  
This rule applies when the required output is `print_ready` and the starting stock does not include `runtime_ready`. Installing `print_ready` directly is the legal path, while installing non-essential components (e.g., `export`, `font`, `text`) risks voiding the image due to missing prerequisites or unnecessary steps.  

**Unresolved Cases:**  
- The failure of `install_export` in the trajectory may stem from an untested dependency (e.g., `layout_ready` or `pdf_ready`), but the evidence does not confirm this.  
- The absence of `print_ready` in the final outputs indicates that the correct action was not taken, but this does not rule out alternative paths (e.g., installing `print` before `export`).  

**Preserved Alternatives:**  
- The trajectory’s failure does not definitively prove `install_export` is unnecessary; it may have been a valid step in a different workflow.  
- The prerequisite for `install_export` could involve components not observed in the available outputs (e.g., `layout_ready`), but this remains untested.  

**Observations:**  
- The trajectory installed `glyph`, `raster`, `font`, and `text` without issue, but `install_export` failed due to a missing prerequisite.  
- The required output `print_ready` was never installed, leading to task failure.  
- `inspect` could have confirmed the absence of `print_ready` earlier, avoiding unnecessary steps.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: runtime_ready not in available_outputs | provides: runtime_ready]  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
3. Install `glyph`, `raster`, `font`, and `text` as required.  
4. Attempt `install_print` to produce `print_ready`.  
5. Confirm `print_ready` is in `available_outputs` before submission.  

## Constraints / Guardrails
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  
- Prerequisite validation: Always use `inspect` before installing components that depend on `runtime_ready`.
