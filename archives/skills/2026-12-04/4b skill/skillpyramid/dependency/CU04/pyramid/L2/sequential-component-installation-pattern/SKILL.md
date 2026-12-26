---
name: sequential-component-installation-pattern
description: |
  A high-level framework for managing dependency-based component installations to achieve a required output through sequential execution.
---

# Sequential Component Installation Pattern

## Purpose
A reusable abstract skill that defines the schema for installing components in a defined sequence to enable a required output, ensuring all prerequisites are met before finalization.

## When to Use
When a task requires installing multiple components in a specific order to achieve a target output, such as `export_ready`, `pdf_ready`, or `screen_ready`.

## Inputs / Expected Context
- A required output (e.g., `export_ready`, `pdf_ready`).  
- A list of components to install in sequence, with explicit or inferred dependencies.  
- Available outputs from the work image (e.g., `runtime_ready`, `glyph_ready`).  

## Workflow
1. **Identify Prerequisites**: Determine the sequence of components needed to enable the required output.  
2. **Install in Order**: Execute installations in the defined sequence, ensuring each component is installed only after its prerequisites are ready.  
3. **Validate Progress**: Confirm that each installation step reduces work units and adds the corresponding output to `available_outputs`.  
4. **Submit When Ready**: Finalize the work order once the required output is achieved and all prerequisites are met.  

## Verification
- Check that the required output is in `available_outputs`.  
- Confirm that no irreversible failures (e.g., `candidate_void`) occurred during installation.  
- Ensure that only missing components needed for the required output were installed.  

## Constraints / Guardrails
- **Single-Use Installation**: Install components only once and avoid reinstalling already ready components.  
- **Dependency Chain**: Follow the sequence of installations as defined by the task’s dependencies.  
- **Required Output Focus**: Prioritize installing components necessary for the target output, not unrelated ones.  

## Output
A completed work order with the required output (`export_ready`, `pdf_ready`, etc.) achieved through a validated sequence of component installations.
