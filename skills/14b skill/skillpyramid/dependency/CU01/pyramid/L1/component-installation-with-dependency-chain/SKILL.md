---
name: component-installation-with-dependency-chain
description: |
  High-level pattern for installing components with prerequisite dependencies
---

### Component Installation with Dependency Chain  

**Purpose**  
Define a procedural framework for installing components that require prerequisite dependencies, ensuring valid installation sequences and efficient resource use.  

**When to Use**  
- When installing any component that depends on other components (e.g., Export, Layout, PDF).  
- When reusing existing outputs to avoid redundant work.  
- When submitting only after confirming the target output is ready.  

**Inputs / Expected Context**  
- A target output (e.g., `export_ready`, `layout_ready`).  
- A work image with starting_stock containing some pre-installed components.  
- A list of available_outputs to identify prerequisites.  

**Workflow**  
1. **Inspect** the work image to identify available outputs and remaining resources.  
2. **Identify prerequisites** for the target component (e.g., `runtime_ready`, `glyph_ready`) using the observed dependency chain.  
3. **Install missing prerequisites** in the correct sequence, reusing existing outputs where possible.  
4. **Install the target component** only after all prerequisites are satisfied.  
5. **Submit** the work image immediately after the target output is confirmed via inspection.  

**Verification**  
- Confirm the target output (e.g., `export_ready`) is present in `available_outputs`.  
- Ensure no invalid_actions or voided images occurred during installation.  

**Constraints / Guardrails**  
- Avoid installing components with unmet prerequisites (risking image void).  
- Minimize calls by reusing existing outputs and avoiding unnecessary installations.  
- Submit only when the required output is explicitly confirmed.  

**Output**  
A completed work image with the target output ready and no unresolved dependencies.
