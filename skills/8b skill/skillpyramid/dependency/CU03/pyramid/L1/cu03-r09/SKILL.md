---
name: dependency-cu03-cu03-r09
description: |
  Sequential Component Installation for PDF Readiness with Reuse
---

# Sequential Component Installation for PDF Readiness  

## Purpose  
Installs components in a validated sequence to achieve `pdf_ready` output, reusing shared prerequisite validation logic.

## When to Use  
Use this skill when installing components in the order `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` to ensure all prerequisites for `pdf_ready` are met. It applies when sequential installation is required and shared validation is needed for each step.

## Inputs / Expected Context  
- `available_outputs`: List of pre-installed components from `starting_stock` or prior installations.  
- `install_tool`: The specific tool (e.g., `install_runtime`, `install_glyph`) for each target component.  
- `required_output`: The output produced by the installation (e.g., `runtime_ready`, `pdf_ready`).  

## Workflow  
1. **Install Runtime**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_runtime | provides: runtime_ready]  
   - Validate `runtime` prerequisites using shared validation logic.  
   - Install `runtime` to produce `runtime_ready`.  

2. **Install Glyph**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_glyph | provides: glyph_ready]  
   - Validate `glyph` prerequisites using shared validation logic.  
   - Install `glyph` to produce `glyph_ready`.  

3. **Install Font**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_font | provides: font_ready]  
   - Validate `font` prerequisites using shared validation logic.  
   - Install `font` to produce `font_ready`.  

4. **Install Text**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_text | provides: text_ready]  
   - Validate `text` prerequisites using shared validation logic.  
   - Install `text` to produce `text_ready`.  

5. **Install Layout**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_layout | provides: layout_ready]  
   - Validate `layout` prerequisites using shared validation logic.  
   - Install `layout` to produce `layout_ready`.  

6. **Install PDF**:  
   [reuse skill: component-installation-prerequisite-validation | when: install_pdf | provides: pdf_ready]  
   - Validate `pdf` prerequisites using shared validation logic.  
   - Install `pdf` to produce `pdf_ready`.  

7. **Submit Installation**:  
   Use `submit_installation` to finalize the work order once `pdf_ready` is confirmed in `available_outputs`.  

## Verification  
- Confirm `pdf_ready` is in `available_outputs` after installation.  
- Validate that all prerequisite checks via `component-installation-prerequisite-validation` succeeded.  

## Constraints / Guardrails  
- **Single-Use Rule**: Any failed prerequisite validation in `component-installation-prerequisite-validation` voids the image.  
- **Reuse Enforcement**: Only use the shared validation skill for prerequisite checks; no local validation logic is allowed.  
- **Component Independence**: Missing components like `export_ready` are tolerated as long as required outputs are met.  

## Output  
- `pdf_ready` produced via sequential installation with shared validation.  
- A valid `available_outputs` list with no prerequisite violations.
