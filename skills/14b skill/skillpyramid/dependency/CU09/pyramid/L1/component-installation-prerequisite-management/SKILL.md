---
name: component-installation-prerequisite-management
description: |
  Abstract Skill: Component Installation with Prerequisite Dependency Chains
---

### Component Installation with Prerequisite Dependency Chains  

**Purpose**  
Define a generalized workflow for installing target components by sequentially addressing prerequisite dependencies, ensuring all required outputs are available before proceeding.  

**When to Use**  
- When installing a component that requires unlisted or implicit dependencies.  
- When verifying that all prerequisites are met before attempting installation to avoid irreversible image voiding.  
- When reusing existing outputs to conserve work units and avoid redundant installations.  

**Inputs / Expected Context**  
- A target component to install (e.g., `export_ready`, `font_ready`, `layout_ready`).  
- A starting image with some pre-installed outputs (e.g., `runtime_ready`).  
- Access to `inspect` to verify `available_outputs` and `remaining_resources`.  

**Workflow**  
1. **Inspect** the current `available_outputs` and `remaining_resources` to identify missing prerequisites.  
2. **Install prerequisites sequentially**:  
   - Identify the dependency chain required for the target component (e.g., `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` for `export_ready`).  
   - Install each prerequisite in order, reusing existing outputs if available.  
3. **Install the target component** only after all prerequisites are confirmed in `available_outputs`.  
4. **Submit** the work image when all required outputs (including the target component) are ready.  

**Verification**  
- Confirm that all prerequisites are present in `available_outputs` before installing the target component.  
- Ensure that no installation attempts are made without validated dependencies to prevent irreversible image voiding.  

**Constraints / Guardrails**  
- **Irreversible Failures**: Installing a component with unmet prerequisites permanently voids the image and ends the order.  
- **Work Unit Conservation**: Reuse existing outputs to avoid unnecessary installation calls.  
- **Order Independence**: Independent components can be reordered, but prerequisite dependencies must be resolved first.  

**Output**  
- A work image with all required outputs (including the target component) ready for submission.
