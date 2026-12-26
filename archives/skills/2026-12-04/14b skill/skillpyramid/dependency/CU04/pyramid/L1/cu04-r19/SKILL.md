---
name: dependency-cu04-cu04-r19
description: |
  Provisional Skill: Text Installation Prerequisites
---

### Provisional Skill: Text Installation Prerequisites  

**Observed Rule**:  
[reuse skill: dependency-chain-installation-process | when: managing sequential dependencies | provides: prerequisite validation and ordered installation] to achieve `text_ready`. This ensures `runtime_ready`, `glyph_ready`, and `font_ready` are installed first (in any order), followed by `install_text`, while avoiding image voiding through proper sequencing.  

**Applicability**:  
- **Supported**: The dependency-chain-installation-process handles implicit dependencies between Runtime, Glyph, Font, and Text components.  
- **Ruled Out**: Direct installation of `text_ready` without prior prerequisites will void the image (per supplier rules).  

**Preserved Scope**:  
Focus on invoking the shared installation process for the specific sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `install_text`, then submit when `text_ready` is confirmed.  

**Inputs / Expected Context**  
- Required_output: `text_ready`  
- Starting_stock must include at least `runtime_ready` (or other prerequisites installable via the shared process)  

**Workflow**  
1. [reuse skill: dependency-chain-installation-process | when: managing sequential dependencies | provides: prerequisite validation and ordered installation]  
   - Automatically installs `runtime_ready`, `glyph_ready`, and `font_ready` in valid sequence  
   - Proceeds to `install_text` when prerequisites are satisfied  
2. Submit via `submit_installation` only when `text_ready` is confirmed  

**Verification**  
- Confirm `episode_completed_operations` includes `install_runtime`, `install_glyph`, `install_font`, and `install_text` in valid order  
- Ensure `submit_installation` is called only when `text_ready` is explicitly available  

**Constraints / Guardrails**  
- Never install `text_ready` directly without prior installation of Runtime, Glyph, and Font  
- Submit only when `text_ready` is confirmed via `inspect`  

**Output**  
- Valid work image with `text_ready` achieved through dependency-chain-installation-process  
- No irreversible failures during installation sequence
