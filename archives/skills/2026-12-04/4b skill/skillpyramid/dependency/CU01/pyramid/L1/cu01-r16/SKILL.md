---
name: dependency-cu01-cu01-r16
description: |
  **Provisional Skill:**
---

The trajectory establishes that installing the `pdf_ready` component fails when its prerequisite is unmet, leading to a task failure. This skill delegates the installation sequence to a core reusable pattern while preserving the failure condition analysis.  

# Component Installation Sequence  

## Purpose  
Delegate installation sequence execution to a core reusable pattern while maintaining failure condition analysis for prerequisite dependencies.  

## When to Use  
When installing components that require a specific sequence of prerequisite installations to produce required outputs, and when a prerequisite dependency is unmet.  

## Inputs / Expected Context  
- Available outputs from starting_stock  
- Work units available for installation  
- Required output to achieve (e.g., export_ready, font_ready, layout_ready)  
- Prerequisite dependency status for components  

## Workflow  
[reuse skill: installation-sequence-core | when: installing prerequisite components | provides: installation sequence of runtime, glyph, font, text, layout, pdf, and other components]  
Validate prerequisite dependency status before executing the sequence. If any prerequisite is missing, the installation fails as observed in the trajectory.  

## Verification  
- Core sequence is executed in full  
- Prerequisite dependency status is checked before installation  
- Failure occurs when a prerequisite is unmet (e.g., pdf_ready requires an unlisted dependency)  

## Constraints / Guardrails  
- Core sequence must be executed in full  
- Prerequisite dependency status must be verified before installation  
- Submit only when all requested outputs are ready  
- Single-use installation: reinstalling a component voids the image  

## Output  
Installation sequence execution results with failure condition analysis for unmet prerequisites.
