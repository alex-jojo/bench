---
name: dependency-cu10-cu10-r13
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
This skill delegates the sequential component installation pattern to a reusable mechanism, ensuring components are installed in required order to achieve the target output (`print_ready`).  

**Observed Conditions:**  
- Components are installed in order (e.g., `runtime`, `glyph`, `font`, `text`, `raster`, `print`) until `print_ready` is achieved.  
- Each install step consumes one work unit and reduces remaining calls.  
- Submission occurs when `print_ready` is present.  

**Tested vs. Untested Possibilities:**  
- **Tested:** Sequential installation works as defined.  
- **Untested:** Whether fewer components could be used to achieve `print_ready` without violating dependencies.  

**Alternative Explanations:**  
- Dependencies between components (e.g., `runtime` for `glyph`) are assumed but not explicitly defined.  
- Earlier submission is possible if `print_ready` becomes available sooner.  

**Rule Preservation:**  
- Install only missing components needed for the target output.  
- Submit when all requested outputs are ready.  
- Installation is single-use; reinstalling voids the image.  

# Sequential Component Installation (Delegated)

## Purpose
Delegate sequential component installation to a reusable pattern, ensuring prerequisites are met before each step.

## When to Use
When components must be installed in a specific order to achieve a target output, and dependencies are defined by the system rules.

## Inputs / Expected Context
- Available outputs from the current image
- Target output to achieve (`print_ready`)
- List of components in installation order (`runtime`, `glyph`, `font`, `text`, `raster`, `print`)
- Work units available for installation

## Workflow
1. [inspect] Check available outputs to identify installed components
2. [reuse skill: installation-sequence-pattern | when: installing components in sequence | provides: sequential installation of components to achieve target output]
3. [inspect] Verify that all required components are installed and available
4. [submit_installation] Submit the work image when all target outputs are ready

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
A work image with all required components installed in the specified sequence, and the target output (`print_ready`) achieved
