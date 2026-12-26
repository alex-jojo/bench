---
name: dependency-cu04-cu04-r14
description: |
  Print Installation Prerequisites using dependency-chain-installation-process
---

### Print Installation Prerequisites  

**Purpose**  
Delegate print component installation sequence to the shared dependency chain process, ensuring prerequisite validation and submission compliance.  

**When to Use**  
- When installing `print_ready` with unmet dependencies identified in prior attempts.  
- When leveraging the shared installation process for component sequences.  

**Inputs / Expected Context**  
- Starting_stock with `font_ready`, `glyph_ready`, `runtime_ready`.  
- Available_outputs including `screen_ready`, `text_ready`, `layout_ready`, `preview_ready`.  
- Required_output: `print_ready`.  

**Workflow**  
[reuse skill: dependency-chain-installation-process | when: installing print component with dependencies | provides: validated installation sequence]  
1. Use `inspect` to confirm available outputs and remaining resources.  
2. Execute the shared dependency chain process to install prerequisites (e.g., `raster_ready`, `export_ready`, or `pdf_ready`) before `print_ready`.  
3. Submit via `submit_installation` only when `print_ready` and all dependencies are explicitly ready.  

**Verification**  
- Confirm `episode_completed_operations` includes prerequisite installations (e.g., `raster`, `export`, or `pdf`) followed by `print_ready`.  
- Ensure `submit_installation` is called only after `print_ready` is confirmed.  

**Constraints / Guardrails**  
- Do not install `print_ready` without first identifying and installing its specific prerequisite (e.g., `raster`, `export`, or `pdf`).  
- Reuse existing outputs (e.g., `font`, `glyph`, `layout`, `preview`) to avoid redundant work units.  

**Output**  
- Valid work image with `print_ready` and its prerequisites explicitly installed and submitted.  
- No irreversible failures during the installation sequence.
