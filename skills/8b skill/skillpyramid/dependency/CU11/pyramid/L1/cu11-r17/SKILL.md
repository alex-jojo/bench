---
name: dependency-cu11-cu11-r17
description: |
  Sequential Component Installation for Screen Readiness with Runtime Reuse
---

### Provisional Skill: Sequential Component Installation for Screen Readiness  
**Supported Rule**: To achieve `screen_ready`, install components in the order `Runtime → Glyph → Font → Layout → PDF → Screen`, ensuring prerequisites are met before each step. Submit after all required outputs are available.  
**Applicability**: Valid for work orders requiring `screen_ready` where no starting components are present.  

**Workflow**
1. [reuse skill: install-runtime | when: runtime prerequisite | provides: runtime_ready]
2. Install `Glyph` component using `install_glyph` tool.
3. Install `Font` component using `install_font` tool.
4. Install `Layout` component using `install_layout` tool.
5. Install `PDF` component using `install_pdf` tool.
6. Install `Screen` component using `install_screen` tool.
7. Submit installation when all required outputs are available.

**Verification**
Check that `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `screen_ready` appear in `available_outputs` after installation. This confirms the prerequisite chain is complete.

**Constraints / Guardrails**
- **Single-Use:** Installing any component when its prerequisite is missing voids the image.
- **Order Dependency:** The sequence assumes `Screen` depends on prior components (e.g., `PDF`, `Layout`). Alternative paths may exist but are untested.
- **Runtime Requirement:** `runtime_ready` must be installed first via the dedicated `install-runtime` skill.

**Output**
`screen_ready` is produced through sequential installation of prerequisite components, with `runtime_ready` reused from a dedicated skill.
