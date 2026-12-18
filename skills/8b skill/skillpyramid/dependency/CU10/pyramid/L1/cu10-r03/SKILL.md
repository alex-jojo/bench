---
name: dependency-cu10-cu10-r03
description: |
  Font Installation Workflow with Runtime Prerequisite
---

### Provisional Skill: Font Installation Workflow with Runtime Prerequisite  
**Supported Rules:**  
1. **Required Output Focus:** The task requires delivering `font_ready`, achieved by installing `install_font` after ensuring `runtime_ready`.  
2. **Component Independence:** Other components (e.g., `glyph`) can be installed in any order as long as they are missing, with no inherent dependency on `font_ready`.  
3. **Submission Trigger:** Once `font_ready` is installed, submission (`submit_installation`) completes the task successfully.  

**Observations:**  
- The trajectory now explicitly installs `runtime_ready` before `font_ready`, aligning with the shared prerequisite pattern.  
- The `install_font` step directly produces `font_ready`, satisfying the required output.  

**Unresolved Cases:**  
- **Dependency Uncertainty:** The observed order of installing `runtime` and `glyph` before `font` may still reflect hidden dependencies, but the evidence confirms `runtime_ready` as a mandatory prerequisite.  
- **Generalizability:** This workflow applies to tasks requiring `font_ready` with a runtime dependency.  

**Untested Possibilities:**  
- Installing `font` without `runtime_ready` would fail, as confirmed by the shared part extraction.  
- Reordering installations (e.g., `glyph` → `font` → `runtime`) would violate prerequisites and void the image.  

**Applicability:**  
This skill is valid for tasks requiring `font_ready` with a mandatory `runtime_ready` prerequisite. It does not apply to tasks with explicit dependencies between components.  

```text
[reuse skill: install-runtime | when: runtime_ready is required | provides: runtime_ready]
```  

## Workflow
1. Call `install_runtime` to install the locked Runtime component and produce `runtime_ready`.  
2. Call `install_font` to install the Font component and produce `font_ready`.  
3. Submit the installation with `submit_installation` once both outputs are confirmed.  

## Verification
Check that `runtime_ready` and `font_ready` appear in `available_outputs` after installation.  

## Constraints / Guardrails
- Single-use: Installing `runtime` with missing prerequisites voids the image.  
- No work units consumed during installation.
