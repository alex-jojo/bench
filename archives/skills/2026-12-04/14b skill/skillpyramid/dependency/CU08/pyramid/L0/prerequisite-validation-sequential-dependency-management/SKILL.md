---
name: prerequisite-validation-sequential-dependency-management
description: |
  Validate component installation prerequisites and manage sequential dependencies to avoid image voiding.
---

# Prerequisite Validation and Sequential Dependency Management

## Purpose
Provide a standardized process for verifying installation prerequisites, reusing existing outputs, and managing sequential dependencies to ensure successful component installation without image voiding.

## When to Use
When installing components that require sequential dependencies (e.g., `runtime_ready` → `glyph_ready` → `font_ready`) or verifying if prerequisites are already met to avoid irreversible failures.

## Inputs / Expected Context
- Starting image with known `starting_stock` outputs (e.g., `runtime_ready`, `glyph_ready`).  
- Required output (e.g., `export_ready`, `layout_ready`) to achieve.  
- Available tools for inspecting and installing components.  

## Workflow
1. **Inspect** the current image to identify available outputs and missing prerequisites.  
2. **Install only missing prerequisites** in the correct order (e.g., `runtime_ready` before `glyph_ready`).  
3. **Reuse existing outputs** (e.g., skip installing `runtime_ready` if already present).  
4. **Avoid redundant installations** that do not contribute to the required output.  
5. **Submit** when all required outputs are explicitly listed in `available_outputs`.  

## Verification
- Confirm that all prerequisites for the target component are installed.  
- Ensure no irreversible failures occur due to unmet dependencies.  
- Validate that the required output is present in `available_outputs` before submission.  

## Constraints / Guardrails
- **No component installation** may proceed without verified prerequisites.  
- **Redundant installations** (e.g., reinstalling `runtime_ready`) void the image.  
- **Independent legal installations** may be reordered, but dependencies must be resolved sequentially.  

## Output
A completed work image with all required outputs (e.g., `export_ready`, `layout_ready`) installed without voiding the image.
