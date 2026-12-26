---
name: sequential-component-installation-pattern
description: |
  High-level pattern for installing components with ordered prerequisites through sequential verification and reuse
---

### Sequential Component Installation Pattern  

**Purpose**  
Provide a structured, generalized approach to installing components with ordered prerequisites by resolving dependencies through incremental verification, sequential installation, and reuse of existing outputs to ensure target output readiness before submission.  

**When to Use**  
- When installing a component that depends on other components being installed in a specific order.  
- When reusing outputs from prior installations to avoid redundant work.  
- When submitting only after confirming the target output is ready.  

**Inputs / Expected Context**  
- Target component to install (e.g., `export_ready`, `pdf_ready`).  
- Available outputs from `starting_stock` or prior installations.  
- Remaining work units and calls to manage resource constraints.  

**Workflow**  
1. **Inspect** the current state to identify available outputs and remaining resources.  
2. **Identify prerequisites** for the target component (e.g., `runtime_ready`, `glyph_ready`).  
3. **Install missing prerequisites** in the required sequence, reusing existing outputs when possible.  
4. **Install the target component** only after all prerequisites are satisfied.  
5. **Submit** the work image immediately when the target output is confirmed in `available_outputs`.  

**Verification**  
- Confirm the target output is in `available_outputs` before submission.  
- Ensure no irreversible failures occurred during installation steps.  

**Constraints / Guardrails**  
- Do not install a component without verifying its prerequisites are met.  
- Avoid installing extraneous components that are not required for the target output.  
- Submit only when the target output is explicitly ready; premature submission voids the image.  

**Output**  
- A successfully installed target component (e.g., `export_ready`, `pdf_ready`) with no irreversible failures.
