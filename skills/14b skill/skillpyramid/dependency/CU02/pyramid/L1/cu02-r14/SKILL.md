---
name: dependency-cu02-cu02-r14
description: |
  Provisional Skill: Print Component Installation Dependency
---

### Provisional Skill: Print Component Installation Dependency

**Observed Conditions**  
- The required output `print_ready` was not achieved in the trajectory.  
- The attempt to install `preview_ready` failed due to a `missing_processing_prerequisite`, indicating that `preview` depends on unmet dependencies (not explicitly identified in the evidence).  
- The initial state included `runtime_ready`, but no other components were pre-installed.  

**Supported Rules**  
1. **Direct Installation of Print**: The `install_print` tool produces `print_ready` directly, with no explicit prerequisites listed in the tool description. This suggests that `print_ready` may not require intermediate components like `preview` or `layout`.  
2. **Avoid Unnecessary Components**: Installing unrelated components (e.g., `preview`) risks voiding the image if their prerequisites are unmet, as seen in the failed step.  

**Unresolved Cases**  
- Whether `print_ready` implicitly depends on other components (e.g., `layout` or `export`) not explicitly stated in the tool descriptions.  
- The exact prerequisites for `preview` (e.g., whether `layout_ready` or `export_ready` is required).  

**Actionable Insight**  
[reuse skill: runtime-installation-prerequisite | when: before installing print | provides: foundational runtime environment]  
Prioritize installing `install_print` directly to achieve `print_ready`, avoiding intermediate components unless explicitly required by the task. Inspect available outputs and prerequisites before installing non-essential tools.

## Purpose
Ensure the foundational Runtime environment is installed before attempting Print component installation, while avoiding unnecessary dependencies.

## When to Use
When installing the Print component (`install_print`) and confirming `print_ready`, after ensuring the Runtime prerequisite is satisfied.

## Inputs / Expected Context
- `runtime_ready` must be available in the current image (via reuse of `runtime-installation-prerequisite`).

## Workflow
1. Reuse `runtime-installation-prerequisite` to ensure `runtime_ready` is available.  
2. Execute `install_print` to produce `print_ready`.  
3. Confirm `print_ready` is available via inspection.

## Verification
- `runtime_ready` must be available before executing `install_print`.  
- `print_ready` must be available in the current image after installation.

## Constraints / Guardrails
- Runtime must be installed before any dependent component (including Print) to avoid irreversible failure.  
- Reinstalling Runtime after it is already ready will void the image.  
- Avoid installing unrelated components (e.g., `preview`) unless explicitly required by the task.

## Output
- `print_ready` (the Print component installation result)
