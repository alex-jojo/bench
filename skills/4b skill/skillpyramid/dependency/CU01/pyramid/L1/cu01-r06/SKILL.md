---
name: dependency-cu01-cu01-r06
description: |
  **Provisional Skill:**
---

The trajectory demonstrates that installing non-essential components (e.g., `install_preview`) after achieving the required output (`glyph_ready`) can trigger a task failure if prerequisites are unmet. This skill delegates to a standardized sequential installation process to ensure prerequisite compliance.

# Provisional Skill: Dependency-CU01-CU01-R06

## Purpose  
Delegate sequential component installation to a standardized workflow while maintaining prerequisite validation.

## When to Use  
When a required output depends on a chain of prerequisite components installed in a specific order, and the installation sequence is well-defined.

## Inputs / Expected Context  
- `available_outputs` containing pre-installed components  
- `required_output` to achieve  
- `starting_stock` with initial component states  

## Workflow  
1. **Inspect** available outputs to identify missing prerequisites.  
2. [reuse skill: sequential-component-installation | when: required_output is needed | provides: sequential installation of components]  
3. **Verify** the installation sequence completes successfully.  
4. **Submit** when all required outputs are ready.  

## Verification  
- The sequential installation process completes without voiding the image.  
- `required_output` is confirmed in `available_outputs`.  

## Constraints / Guardrails  
- The delegated installation process adheres to the specified sequence.  
- Missing prerequisites from the sequence void the image.  
- Submit only when all required outputs are ready.  

## Output  
Components installed in sequence, with `required_output` confirmed.
