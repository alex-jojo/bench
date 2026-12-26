---
name: component-installation-with-dependency-chain-validation
description: |
  Higher-level pattern for installing components with explicit prerequisite validation
---

### Component Installation with Dependency Chain Validation  

**Purpose**  
Define a procedural schema for installing components in a sequence where each step's prerequisites are explicitly validated to avoid irreversible image voiding.  

**When to Use**  
- When installing components that depend on prior outputs (e.g., `export_ready` requiring `layout_ready`).  
- When the task requires sequential installation of components with unverified dependencies.  

**Inputs / Expected Context**  
- A target output (e.g., `export_ready`, `pdf_ready`) requiring a chain of prerequisites.  
- Available outputs from `starting_stock` or prior installations.  
- A work unit budget to execute installations and inspections.  

**Workflow**  
1. **Inspect** available outputs to confirm prerequisites for the target component.  
2. **Install components in sequence**, ensuring each step’s prerequisites are met (e.g., `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready`).  
3. **Avoid redundant installations** or installations of unrelated components (e.g., skipping `export` if `pdf` is the required output).  
4. **Submit immediately** once the required output is confirmed in `available_outputs`.  

**Verification**  
- Confirm `required_output` is present in `available_outputs` before submission.  
- Ensure no irreversible failures occurred during installation steps.  

**Constraints / Guardrails**  
- Installing a component without its prerequisites voids the image.  
- Reinstalling an already-ready component voids the image.  
- Submit only when the target output is fully achieved.  

**Output**  
A work image with the target component installed and validated, submitted upon completion.
