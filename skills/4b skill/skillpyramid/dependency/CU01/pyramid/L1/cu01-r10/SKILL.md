---
name: dependency-cu01-cu01-r10
description: |
  **Provisional Skill:** Delegates sequential component installation to a standardized workflow for resolving missing prerequisites in pdf_ready installation
---

# Provisional Skill: Dependency Management

## Purpose  
Delegate sequential component installation to a standardized workflow for resolving missing prerequisites in pdf_ready installation

## When to Use  
When resolving missing prerequisites for pdf_ready installation that require a specific component sequence

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` to achieve (pdf_ready)  
- `starting_stock` with initial component states  
- `sequential-component-installation` skill for workflow delegation  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: required_output is pdf_ready | provides: sequential installation of components]  
3. **Verify** installation sequence completes successfully with all required components.  
4. **Submit** when pdf_ready is confirmed in available_outputs.  

## Verification  
- All components in the sequence (runtime → glyph → font → text → layout → pdf → export) are installed in order.  
- pdf_ready is confirmed in available_outputs.  

## Constraints / Guardrails  
- Delegates installation sequence to standardized workflow.  
- Missing prerequisites void the image.  
- Submit only when pdf_ready is ready.  

## Output  
Components installed in sequence, with pdf_ready confirmed through standardized workflow.
