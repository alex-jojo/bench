---
name: dependency-cu03-cu03-r10
description: |
  Skill: PDF Installation Prerequisites
---

# Skill: PDF Installation Prerequisites  
## Purpose  
Enforces prerequisite validation for `pdf_ready` installation using a shared validation mechanism.  

## When to Use  
Use this skill when installing `pdf_ready` and ensuring all required components (e.g., `layout_ready`, `text_ready`) are available before proceeding.  

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: `install_pdf` tool for `pdf_ready` installation.  

## Workflow  
1. **Reuse Validation**: [reuse skill: component-installation-prerequisite-validation | when: install_pdf | provides: pdf_ready]  
   - Leverages shared prerequisite validation to ensure `pdf_ready` dependencies (e.g., `layout_ready`, `text_ready`) are met.  
2. **Install PDF**: Execute `install_pdf` to produce `pdf_ready` only if prerequisites are validated.  

## Verification  
- Confirm `pdf_ready` is in `available_outputs` after successful installation.  
- Ensure no prerequisite violations occurred during the process.  

## Constraints / Guardrails  
- **Single-Use Rule**: Installing `pdf_ready` without prerequisites voids the image.  
- **Dependency Rule**: Prerequisites like `layout_ready` or `text_ready` must be installed before `pdf_ready`.  

## Output  
- `pdf_ready` produced by `install_pdf` if prerequisites are satisfied.  
- Updated `available_outputs` with no missing_processing_prerequisite errors.
