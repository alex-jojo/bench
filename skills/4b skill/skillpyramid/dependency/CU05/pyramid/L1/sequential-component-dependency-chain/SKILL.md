---
name: sequential-component-dependency-chain
description: |
  A higher-level pattern for installing components in a hierarchical, sequential order to achieve specific outputs, ensuring dependencies are met before proceeding.
---

# Sequential Component Dependency Chain for Output Achievement  

## Purpose  
A higher-level pattern for installing components in a hierarchical, sequential order to achieve specific outputs, ensuring dependencies are met before proceeding.  

## When to Use  
When a task requires installing components in a specific order to fulfill required outputs, such as `export_ready`, `pdf_ready`, or `screen_ready`.  

## Inputs / Expected Context  
- A list of required outputs (e.g., `export_ready`, `pdf_ready`).  
- A sequence of component installations (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, `export`).  
- Available outputs from starting stock or previously installed components.  

## Workflow  
1. **Install components in the specified order** to satisfy dependencies.  
   - Each component must be installed only after its prerequisites are met.  
   - Use `install_*` tools for each component (e.g., `install_runtime`, `install_glyph`).  
2. **Verify availability of outputs** after each installation step.  
   - Confirm `available_outputs` includes the newly installed component.  
3. **Submit the work image** only when all required outputs are ready.  
   - Use `submit_installation` to finalize the task.  

## Verification  
- Check that all required outputs are present in `available_outputs`.  
- Ensure no component was installed without its prerequisites.  
- Confirm submission occurred only after all requested outputs were achieved.  

## Constraints / Guardrails  
- Install components in the specified order; deviations void the image.  
- Do not install components already ready or with missing prerequisites.  
- Reuse supplied outputs (e.g., `runtime_ready` from starting stock).  
- Submit only when all requested outputs are confirmed.  

## Output  
A successfully completed task where all required outputs are achieved through a validated sequence of component installations.
