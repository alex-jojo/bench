---
name: component-installation-prerequisite-chain-pattern
description: |
  High-level abstraction for managing sequential component installation dependencies across all system modules
---

### Component Installation Prerequisite Chain Pattern  

**Purpose**  
Define a generalized framework for resolving prerequisite dependencies in component installation workflows, ensuring valid execution sequences and preventing irreversible image voiding.  

**When to Use**  
When installing any component that may depend on prior installations (e.g., Font → Glyph → Runtime → Export), or when resolving unmet prerequisites for a target output across multiple system modules.  

**Inputs / Expected Context**  
- Target output (e.g., `export_ready`, `layout_ready`, `print_ready`)  
- Starting stock of pre-installed components  
- Available outputs from prior installations  
- System constraints (e.g., work units, resource limits)  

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
A completed work image with all required outputs ready for submission, following a validated prerequisite dependency chain across any system module.
