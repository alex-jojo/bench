---
name: dependency-cu03-cu03-r01
description: |
  **Provisional Skill:**
---

To achieve the required output `export_ready`, this skill delegates to a standardized installation sequence with prerequisite validation.  

# Provisional Skill  

## Purpose  
Delegates installation of components in a validated sequence to ensure prerequisite components are installed before finalizing the required output.  

## When to Use  
When a specific installation order is required, and each component depends on prior installations.  

## Inputs / Expected Context  
- Required output (e.g., `export_ready`, `font_ready`, `print_ready`)  
- List of components to install in sequence (e.g., `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, `install_pdf`, `install_export`)  
- Available outputs (from `available_outputs`)  

## Workflow  
[reuse skill: installation-sequence-with-prereq-validation | when: required output | provides: validated installation sequence]  
1. Execute the installation sequence for the required output.  
2. Verify that all components are installed in the correct order with prerequisite validation.  
3. Submit when the required output is confirmed.  

## Verification  
- Check that `available_outputs` includes all installed components in the correct order.  
- Confirm the required output is present and no irreversible failures occurred.  

## Constraints / Guardrails  
- Install components only in the specified sequence.  
- Prerequisites must be installed before proceeding to the next step.  
- Missing prerequisites void the installation and end the order.  

## Output  
The required output (e.g., `export_ready`, `font_ready`, `print_ready`) is achieved through the validated installation sequence.
