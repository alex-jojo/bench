---
name: dependency-cu10-cu10-r16
description: |
  **Provisional Skill:**
---

To deliver the workstation with `raster_ready`, delegate to the installation-sequence-pattern for sequential component installation. This ensures prerequisites are met before installing `raster`, avoiding invalid installation attempts.  

# Sequential Component Installation Pattern  

## Purpose  
Use the installation-sequence-pattern to install components in required order, ensuring prerequisites are met before each step.  

## When to Use  
When components must be installed in sequence to achieve a target output, and dependencies between components are defined by system rules.  

## Inputs / Expected Context  
- Available outputs from the current image  
- Target output to achieve (`raster_ready`)  
- List of required components in installation order (`raster`)  
- Work units available for installation  

## Workflow  
1. [inspect] Check available outputs to identify installed components  
2. [reuse skill: installation-sequence-pattern when: raster_ready is target | provides: sequential installation with dependency checks]  
3. [submit_installation] Submit the work image when all target outputs are ready  

## Verification  
- All required components must be present in available_outputs  
- No installation steps were voided due to missing prerequisites  
- The target output is explicitly present in available_outputs  

## Constraints / Guardrails  
- Components must be installed in the specified order  
- Missing prerequisites void the image and end the order  
- Installation of already installed components is invalid  
- Submit only when all target outputs are ready  

## Output  
A work image with all required components installed in sequence, and the target output (`raster_ready`) achieved
