---
name: dependency-cu03-cu03-r12
description: |
  Validates prerequisites for preview installation using shared validation mechanism
---

# Provisional Skill: Preview Installation Prerequisites  
## Purpose  
Validates dependencies for installing `preview_ready` by reusing the shared component-installation-prerequisite-validation skill to ensure prerequisite checks before installation.

## When to Use  
Use this skill when installing `preview_ready` to validate dependencies using the shared prerequisite validation mechanism. It applies to workflows requiring dependency checks before installing `preview_ready`.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The `install_preview` tool for the target component.  
- `required_output`: The output `preview_ready` produced by the installation.  

## Workflow  
1. **Check Dependencies**: Use `[reuse skill: component-installation-prerequisite-validation | when: installing preview_ready | provides: prerequisite validation]` to validate dependencies and ensure all prerequisites are met.  
2. **Install Preview**: Execute `install_preview` to produce `preview_ready` only after successful validation.  
3. **Verify Completion**: Confirm `preview_ready` appears in `available_outputs` and no prerequisite violations occurred.  

## Verification  
- Confirm `preview_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the installation process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `preview_ready` with missing prerequisites voids the image.  
- **Prerequisite Validation**: Delegates to `component-installation-prerequisite-validation` for dependency checks.  
- **No Redundant Installations**: Only install `preview_ready` after confirming all dependencies are satisfied.  

## Output  
- `preview_ready` produced by `install_preview`  
- Valid `available_outputs` with no `missing_processing_prerequisite` errors
