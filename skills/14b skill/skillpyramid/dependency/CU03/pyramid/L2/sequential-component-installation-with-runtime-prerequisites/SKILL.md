---
name: sequential-component-installation-with-runtime-prerequisites
description: |
  Abstract Skill: Manage Sequential Component Installation with Runtime-Dependent Prerequisites
---

### Sequential Component Installation with Runtime-Dependent Prerequisites  

**Purpose**  
This skill defines a high-level pattern for installing components that require sequential prerequisite dependencies, starting with `runtime_ready` as the foundational base. It encapsulates the shared logic of verifying dependencies, installing components in order, and submitting only when all required outputs are ready.  

**When to Use**  
Apply this pattern when installing any component that depends on a chain of prerequisites, particularly when `runtime_ready` is a mandatory starting point. It is suitable for tasks where dependencies are not explicitly documented but must be inferred from observed failures or successful sequences.  

**Inputs / Expected Context**  
- A target output (e.g., `export_ready`, `layout_ready`, `preview_ready`).  
- `starting_stock` containing `runtime_ready` or other prerequisites.  
- Available tools for inspecting `available_outputs` and installing components.  

**Workflow**  
1. **Inspect** the current `available_outputs` and `episode_completed_operations` to infer missing prerequisites.  
2. **Install components sequentially**, starting with `runtime_ready` if not already present, followed by dependencies like `glyph_ready`, `font_ready`, `text_ready`, or others specific to the target output.  
3. **Reuse existing outputs** to avoid redundant installations.  
4. **Submit** only when all required outputs are confirmed in `available_outputs`.  

**Verification**  
- Confirm that all prerequisite components are installed in the correct order.  
- Ensure no unmet dependencies cause the image to void during installation.  

**Constraints / Guardrails**  
- Do not install components unrelated to the target output, as this risks voiding the image due to untested dependencies.  
- Always inspect `available_outputs` before installing to avoid redundant or conflicting steps.  
- Submit only when the target output is explicitly ready.  

**Output**  
A completed work image with the target component installed and all dependencies satisfied, ready for submission.
