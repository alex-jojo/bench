---
name: runtime-glyph-font-text-installation
description: |
  Installs runtime, glyph, font, and text components in sequence to satisfy dependencies
---

### Skill: Runtime-Glyph-Font-Text Installation Sequence  
**Purpose**  
Installs the validated dependency chain of `runtime_ready → glyph_ready → font_ready → text_ready` to fulfill prerequisites for downstream components.  

**When to Use**  
- When `runtime_ready` is available and `text_ready` is required as a prerequisite for other components (e.g., `layout_ready`, `export_ready`, `pdf_ready`).  
- Before installing components with dependencies on `font_ready`, `glyph_ready`, or `text_ready`.  

**Inputs / Expected Context**  
- `runtime_ready` must be present in `available_outputs` to initiate the sequence.  
- No other components in the sequence (`glyph_ready`, `font_ready`, `text_ready`) should already be installed to avoid redundancy.  

**Workflow**  
1. [install_runtime | when: runtime_ready | provides: runtime_ready]  
2. [install_glyph | when: glyph_ready | provides: glyph_ready]  
3. [install_font | when: font_ready | provides: font_ready]  
4. [install_text | when: text_ready | provides: text_ready]  

**Verification**  
- Confirm `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` are in `available_outputs`  
- Ensure no irreversible failures occurred during installation  

**Constraints / Guardrails**  
- Must install components in sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready`  
- Missing any step voids the image and ends the order  
- Cannot install non-sequential components (e.g., `layout`, `preview`, `pdf`) without voiding the image  

**Output**  
- `text_ready` as the final output of the sequence
