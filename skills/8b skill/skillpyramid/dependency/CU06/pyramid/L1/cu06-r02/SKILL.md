---
name: dependency-cu06-cu06-r02
description: |
  Skill: Export Prerequisite Dependency with shared validation
---

### Skill: Export Prerequisite Dependency  
**Supported Rule**: Installing `export_ready` requires validated prerequisites through shared validation logic.  
**Applicability**: Applies when `export_ready` installation is attempted with incomplete dependencies.  
**Unresolved Case**: Prerequisite validation is delegated to shared logic; specific dependency failures are inferred from shared inspection.  
**Evidence Rules Out**: Missing prerequisites (e.g., `layout_ready`, `pdf_ready`) trigger `missing_processing_prerequisite` via shared validation.  
**Observation**: Trajectory confirms failure when `export_ready` is installed without validated dependencies.

## Purpose  
Handles export-specific installation via shared prerequisite validation logic.

## When to Use  
Before installing `export_ready` when dependency validation is required.

## Inputs / Expected Context  
- `available_outputs` with `glyph_ready`, `font_ready`, `runtime_ready`  
- `starting_stock` with base components  
- `work_units` for installation steps  

## Workflow  
1. [reuse skill: prerequisite-validation-installation | when: validating export dependencies | provides: sequential prerequisite checks]  
2. If work units are insufficient, skip installation.  
3. Otherwise, install `export_ready` after dependency validation.  

## Verification  
- Confirm `export_ready` is in `available_outputs` after successful validation.  
- Validate failure occurs when prerequisites are unmet via shared inspection.  

## Constraints / Guardrails  
- Depends on shared validation for prerequisite checks.  
- Work units required for installation.  
- No standalone dependency resolution logic.  

## Output  
- `export_ready` if prerequisites are met  
- `missing_processing_prerequisite` if dependencies are unmet
