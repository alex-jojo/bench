---
name: component-installation-prerequisite-chain-management
description: |
  High-level pattern for installing components with ordered prerequisite dependencies
---

### Component Installation Prerequisite Chain Management  

**Purpose**  
Provide a structured approach to installing components that require sequential prerequisite fulfillment to avoid image voiding and ensure successful submission.  

**When to Use**  
When installing components that depend on prior installations (e.g., Font → Glyph → Runtime → Export), or when resolving unmet prerequisites for a target output.  

**Inputs / Expected Context**  
- Required output (e.g., `export_ready`, `layout_ready`, `print_ready`)  
- Starting stock of pre-installed components  
- Available outputs from prior installations  

**Workflow**  
1. **Inspect** available outputs and remaining resources to identify prerequisites for the target component.  
2. **Identify dependency chain** by analyzing observed success/failure patterns (e.g., `runtime_ready` → `glyph_ready` → `font_ready` → `export_ready`).  
3. **Install missing prerequisites** in the correct sequence, ensuring no prior dependencies are unmet.  
4. **Reuse existing outputs** (e.g., `runtime_ready` from starting_stock) to minimize redundant installations.  
5. **Submit** only when all required outputs for the target component are confirmed as ready.  

**Verification**  
- Confirm all components in the dependency chain are installed and available in `available_outputs`.  
- Ensure no irreversible failures occurred during installation.  

**Constraints / Guardrails**  
- Do not install a component without first validating its prerequisites via `inspect`.  
- Avoid installing components in parallel if dependencies require strict ordering.  
- Use the fewest calls by reusing completed outputs and avoiding redundant installations.  

**Output**  
A completed work image with all required outputs ready for submission, following a validated prerequisite dependency chain.
