---
name: dependency-cu08-cu08-r02
description: |
  Installs export_ready component after shared foundational components
---

### Provisional Skill: Export Installation Dependency with Shared Component Reuse

**Purpose**  
Installs required components for export readiness by reusing a shared component installation sequence.

**When to Use**  
When installing `export_ready` and ensuring all foundational components (`runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `raster_ready`, `pdf_ready`) are available.

**Inputs / Expected Context**  
- Starting stock with no pre-installed components  
- Available work units for installation steps  
- No prior installation of the seven shared components  

**Workflow**  
1. [reuse skill: sequential-component-installation | when: "install shared components" | provides: "runtime, glyph, font, text, layout, raster, pdf readiness"]  
2. Verify `layout_ready` and `pdf_ready` are in `available_outputs` via `inspect`  
3. Install `export_ready` using `install_export` if prerequisites are met  

**Verification**  
Confirm all seven shared components are in `available_outputs` before attempting export installation. Submission is only valid when export dependencies are satisfied.

**Constraints / Guardrails**  
- Strict dependency order: skipping the shared component sequence voids the image  
- Each component must be installed exactly once via the shared sequence  
- Missing prerequisites at any step causes irreversible failure  

**Output**  
`export_ready` component installed with all foundational dependencies fulfilled
