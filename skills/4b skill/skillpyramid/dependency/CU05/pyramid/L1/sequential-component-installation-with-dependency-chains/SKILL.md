---
name: sequential-component-installation-with-dependency-chains
description: |
  A high-level pattern for installing components in a required order to achieve a target output, ensuring all dependencies are met.
---

# Sequential Component Installation with Dependency Chains  

## Purpose  
Provide a structured workflow for installing components in a specific sequence to achieve a target output, ensuring all prerequisites are fulfilled to avoid irreversible failures.  

## When to Use  
When a task requires installing components in a strict dependency chain to achieve a target output, such as `export_ready`, `font_ready`, or `print_ready`, while adhering to single-use installation rules.  

## Inputs / Expected Context  
- A target output (e.g., `export_ready`, `font_ready`, `print_ready`).  
- A list of components to install in the correct sequence (e.g., `install_runtime`, `install_glyph`, `install_font`).  
- Initial state of available outputs (e.g., `runtime_ready`).  

## Workflow  
1. **Install Components in Order**: Execute installations sequentially, ensuring each component is installed only after its prerequisites are met.  
2. **Verify Prerequisites**: Confirm that all required components are installed and available in `available_outputs` before proceeding.  
3. **Submit When Ready**: Use `submit_installation` only after all requested outputs are explicitly ready, regardless of remaining work units.  
4. **Handle Failures**: If a component installation fails due to missing prerequisites, the image is voided and the task ends immediately.  

## Verification  
- Confirm that all requested outputs are present in `available_outputs` and match the target.  
- Validate that no unnecessary installations were performed that could have voided the image.  

## Constraints / Guardrails  
- **Order Dependency**: Components must be installed in the specified sequence to avoid voiding the image.  
- **Single-Use Rule**: Installing a component already ready or with missing prerequisites voids the image.  
- **No Redundancy**: Only install components required for the target output; avoid redundant or untested steps.  

## Output  
The target output (e.g., `export_ready`, `font_ready`, `print_ready`) is achieved through a validated sequence of component installations, ensuring all dependencies are met.
