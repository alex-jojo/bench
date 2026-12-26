---
name: dependency-cu08-cu08-r04
description: |
  Skill: Dependency-Aware Component Installation
---

### Skill: Dependency-Aware Component Installation  
**Supported Rules**  
1. **Install Required Components First**: Prioritize installing the target component (`font_ready`) using [reuse skill: runtime-glyph-font-text-installation | when: runtime_ready | provides: text_ready] before non-essential ones (e.g., `pdf_ready`).  
2. **Prerequisite Validation**: Ensure all prerequisites for a component are met before installation. For example, `pdf_ready` may depend on components not installed in this case (e.g., `layout_ready` or `raster_ready`).  
3. **Avoid Redundant Installations**: Installing components not required for the task (e.g., `text_ready`, `preview_ready`) may consume work units or create dependencies that invalidate the image.  

**Applicability**  
- Valid for workflows where the target output is explicitly defined (e.g., `font_ready`).  
- Applicable when starting stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases**  
- **Untested Possibility**: The failure during `pdf_ready` installation might stem from a missing prerequisite (e.g., `layout_ready`), but the trajectory does not confirm this.  
- **Ruled Out**: The `font_ready` installation was successful, so its prerequisites (e.g., `runtime_ready`) were already met through the shared sequence.  

**Preserved Alternatives**  
- The `pdf_ready` failure could be due to a missing dependency or an invalid installation sequence.  
- The `text_ready` installation may or may not be necessary for the task, as the required output (`font_ready`) was achieved independently via the shared sequence.  

**Observations**  
- `font_ready` was installed successfully after `glyph_ready` and `runtime_ready`, indicating those components were prerequisites.  
- The task failed due to a void caused by `pdf_ready` installation, highlighting the risk of adding non-essential components.
