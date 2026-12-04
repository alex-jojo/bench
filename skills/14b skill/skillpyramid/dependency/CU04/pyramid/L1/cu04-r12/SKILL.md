---
name: dependency-cu04-cu04-r12
description: |
  Provisional Skill: Preview Installation Prerequisite Dependency (using shared installation process)
---

### Provisional Skill: Preview Installation Prerequisite Dependency  

**Purpose**  
Delegate preview_ready installation sequence management to the shared dependency chain process, ensuring prerequisite validation and correct submission timing.  

**When to Use**  
- When installing `preview_ready` with dependencies beyond `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`.  
- When resolving "missing_processing_prerequisite" errors for preview installation.  

**Inputs / Expected Context**  
- Starting_stock with `runtime_ready` (supplied).  
- Available_outputs including `glyph_ready`, `font_ready`, `text_ready`.  
- Required_output: `preview_ready`.  

**Workflow**  
[reuse skill: dependency-chain-installation-process | when: preview installation with dependencies | provides: prerequisite validation and submission for preview_ready]  
1. Use the shared installation process to validate and install any missing prerequisites (e.g., `layout_ready`, `raster_ready`).  
2. Submit via `submit_installation` only when `preview_ready` is confirmed ready.  

**Verification**  
- Confirm `episode_completed_operations` includes prerequisite installations (e.g., `layout_ready`) before `preview_ready`.  
- Ensure `submit_installation` is called only when `preview_ready` is explicitly available.  

**Constraints / Guardrails**  
- Follow shared process constraints: never install components with unmet prerequisites.  
- Submit only when `preview_ready` is confirmed ready via the shared process.  

**Output**  
- Valid work image with `preview_ready` installed and submitted, or explicit error indicating unresolved prerequisites.
