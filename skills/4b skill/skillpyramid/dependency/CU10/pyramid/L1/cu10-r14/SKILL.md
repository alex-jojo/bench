---
name: dependency-cu10-cu10-r14
description: |
  **Provisional Skill:**
---

A skill that delegates sequential component installation to the installation-sequence-pattern, ensuring prerequisites are met before installing components that failed in previous attempts.  

# Sequential Component Installation for Print Ready  

## Purpose  
A standardized workflow for installing components in the correct sequence to achieve the `print_ready` target output, ensuring prerequisites are met before installation.  

## When to Use  
When components must be installed in a specific order to achieve the `print_ready` output, and dependencies between components are defined by the system rules.  

## Inputs / Expected Context  
- Available outputs from the current image  
- Target output: `print_ready`  
- List of required components in installation order: `glyph_ready`, `font_ready`, `layout_ready`, `text_ready`, `runtime_ready`  
- Work units available for installation  

## Workflow  
1. [reuse skill: installation-sequence-pattern | when: components must be installed in sequence | provides: sequential installation with dependency checks]  
   - This pattern ensures components are installed in the correct order: `glyph_ready`, `font_ready`, `layout_ready`, `text_ready`, `runtime_ready`  
   - The pattern automatically verifies prerequisites before each installation step  
2. [inspect] Verify that `print_ready` is present in available_outputs  
3. [submit_installation] Submit the work image when `print_ready` is achieved  

## Verification  
- `print_ready` must be explicitly present in available_outputs  
- No installation steps were voided due to missing prerequisites  
- The `print_ready` output is achieved through the sequential installation pattern  

## Constraints / Guardrails  
- Components must be installed in the specified order: `glyph_ready`, `font_ready`, `layout_ready`, `text_ready`, `runtime_ready`  
- Missing prerequisites void the image and end the order  
- Installation of already installed components is invalid  
- Submit only when `print_ready` is explicitly present in available_outputs  

## Output  
A work image with `print_ready` achieved through sequential component installation, ensuring all prerequisites are met before each step.
