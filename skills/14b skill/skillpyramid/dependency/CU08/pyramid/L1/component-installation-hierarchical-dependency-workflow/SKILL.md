---
name: component-installation-hierarchical-dependency-workflow
description: |
  Abstract Skill: Install a component by sequentially verifying and fulfilling its hierarchical prerequisite dependencies in a strict order, with explicit dependency chains and submission constraints to avoid image voiding
---

# Component Installation with Hierarchical Dependency Workflow  

## Purpose  
Provide a high-level procedural framework for installing a specific component by sequentially verifying and fulfilling its hierarchical prerequisite dependencies, ensuring no irreversible failures occur during the process.  

## When to Use  
Use this pattern when installing any component that requires a strict, hierarchical dependency chain (e.g., Runtime → Glyph → Font → Text → Layout → Raster → Screen → Export) and explicit prerequisite verification. It applies to tasks where the target output depends on prior installations of other components in a defined order.  

## Inputs / Expected Context  
- A target component to install (e.g., Export, Font, Glyph, etc.).  
- Available outputs from the starting_stock (e.g., runtime_ready, font_ready, glyph_ready).  
- A clear understanding of the component’s hierarchical dependency chain (explicit or inferred from prior failures).  

## Workflow  
1. **Inspect** the current available outputs and remaining resources to identify missing prerequisites in the hierarchical chain.  
2. **Install prerequisites** in the required sequence (e.g., Runtime → Glyph → Font → Text → Layout → Raster → Screen → Export), ensuring each step is legally ordered and prerequisites are met.  
3. **Install the target component** only after all prerequisites in the dependency chain are confirmed.  
4. **Submit** the work order immediately after achieving the required output to avoid unnecessary installations that risk voiding the image.  

## Verification  
- Confirm that all required outputs (e.g., `target_ready`) are present in `available_outputs` before submission.  
- Ensure no untested or redundant installations were performed that could trigger a `missing_processing_prerequisite` error.  
- Validate that the installation sequence adheres to the hierarchical dependency chain without skipping or reordering critical prerequisites.  

## Constraints / Guardrails  
- Do not install a component twice; reinstallation voids the image.  
- Avoid speculative installations of unrelated components (e.g., installing `print_ready` when `layout_ready` is untested).  
- Submit only after the target output is achieved to minimize work unit consumption and avoid irreversible failures.  
- Strictly follow the hierarchical dependency chain; deviations may trigger voiding.  

## Output  
A work image with the target component installed and all required outputs confirmed, submitted successfully without voiding the image.
