---
name: component-installation-prerequisite-dependencies
description: |
  Abstract Skill: Install a component after verifying and fulfilling its prerequisite dependencies in sequence
---

# Component Installation with Prerequisite Dependencies  

## Purpose  
Provide a high-level procedural framework for installing a specific component by sequentially verifying and fulfilling its prerequisite dependencies, ensuring no irreversible failures occur during the process.  

## When to Use  
Use this pattern when installing any component that requires sequential or conditional prerequisite checks (e.g., Font, Glyph, Layout, PDF, Print, etc.). It applies to tasks where the target output depends on prior installations of other components.  

## Inputs / Expected Context  
- A target component to install (e.g., Export, Font, Glyph, etc.).  
- Available outputs from the starting_stock (e.g., runtime_ready, font_ready, glyph_ready).  
- A clear understanding of the component’s dependency chain (explicit or inferred from prior failures).  

## Workflow  
1. **Inspect** the current available outputs and remaining resources to identify missing prerequisites.  
2. [reuse skill: component-installation-hierarchical-dependency-workflow | when: installing component with hierarchical dependencies | provides: sequential prerequisite verification]  
3. **Install the target component** only after all prerequisites are confirmed.  
4. **Submit** the work order immediately after achieving the required output to avoid unnecessary installations that risk voiding the image.  

## Verification  
- Confirm that all required outputs (e.g., `target_ready`) are present in `available_outputs` before submission.  
- Ensure no untested or redundant installations were performed that could trigger a `missing_processing_prerequisite` error.  

## Constraints / Guardrails  
- Do not install a component twice; reinstallation voids the image.  
- Avoid speculative installations of unrelated components (e.g., installing `print_ready` when `layout_ready` is untested).  
- Submit only after the target output is achieved to minimize work unit consumption and avoid irreversible failures.  

## Output  
A work image with the target component installed and all required outputs confirmed, submitted successfully without voiding the image.
