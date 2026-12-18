---
name: dependency-cu04-cu04-r08
description: |
  Installs layout_ready with shared runtime/glyph prerequisites and handles export_ready constraints via reuse of install-runtime-glyph
---

### Purpose
Installs layout_ready with shared runtime/glyph prerequisites and handles export_ready constraints.

### When to Use
When layout_ready installation requires runtime_ready and glyph_ready as prerequisites, and export_ready may have unlisted dependencies. Reuse install-runtime-glyph for shared prerequisites.

### Inputs / Expected Context
Available outputs must include runtime_ready and glyph_ready from install-runtime-glyph, or they must be installable from starting_stock.

### Workflow
1. [reuse skill: install-runtime-glyph | when: font_ready installation requires runtime and glyph | provides: runtime and glyph]
2. Install font_ready using install_font tool.
3. Install text_ready using install_text tool.
4. Install layout_ready using install_layout tool.

### Verification
Confirm layout_ready is present in available_outputs and that runtime_ready/glyph_ready were properly installed via the shared skill.

### Constraints / Guardrails
- Must reuse install-runtime-glyph before font_ready installation.
- Installing any component without its prerequisites voids the image.
- Only install layout_ready after all prior components are successfully installed.
- Export_ready may fail due to unlisted prerequisites; verify system requirements before attempting.

### Output
layout_ready installed, with verified runtime/glyph prerequisites; export_ready may have unlisted dependencies.
