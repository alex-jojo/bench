---
name: component-installation-prerequisite-management
description: |
  Manage component installation by delegating to prerequisite validation and sequential dependency management.
---

# Component Installation with Prerequisite Dependency Management  

## Purpose  
Delegate component installation to a shared process for validating prerequisites, reusing existing outputs, and ensuring sequential dependency resolution without image voiding.  

## When to Use  
When installing components that require sequential dependencies (e.g., Runtime → Glyph → Font → Text → Screen) or verifying if prerequisites are already met to avoid irreversible failures.  

## Inputs / Expected Context  
- Starting image with known `starting_stock` outputs (e.g., `runtime_ready`, `glyph_ready`).  
- Required output (e.g., `export_ready`, `layout_ready`) to achieve.  
- Available tools for inspecting and installing components.  

## Workflow  
1. [reuse skill: prerequisite-validation-sequential-dependency-management | when: installing components with sequential prerequisites | provides: validated dependencies and sequential installation]  
2. Submit when all required outputs are explicitly listed in `available_outputs`.  

## Verification  
- Confirm the shared process ensures all prerequisites for the target component are installed.  
- Ensure no irreversible failures occur due to unmet dependencies.  
- Validate that the required output is present in `available_outputs` before submission.  

## Constraints / Guardrails  
- **No component installation** may proceed without verified prerequisites (managed by the shared process).  
- **Redundant installations** (e.g., reinstalling `runtime_ready`) void the image.  
- **Independent legal installations** may be reordered, but dependencies must be resolved sequentially (enforced by the shared process).  

## Output  
A completed work image with all required outputs (e.g., `export_ready`, `layout_ready`) installed without voiding the image.
