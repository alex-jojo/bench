---
name: dependency-cu09-cu09-r20
description: |
  Provisional Skill: Text Installation Prerequisites
---

### Provisional Skill: Text Installation Prerequisites

**Observed Rules & Applicability:**
- **text_ready** requires **font_ready** and **glyph_ready** as prerequisites (confirmed by successful installation sequence: `install_glyph` → `install_font` → `install_text`).
- **runtime_ready** is pre-supplied and not explicitly required for **text_ready** (starting_stock confirms this).
- Submit immediately when **text_ready** is achieved; unnecessary installations (e.g., `install_raster`) risk voiding the image due to unmet dependencies.

**Evidence-Confirmed Outcomes:**
- Installing `raster` after `text_ready` caused irreversible failure (`missing_processing_prerequisite`), indicating **raster** is unrelated to **text_ready** and likely depends on uninstalled components (e.g., `layout`, `export`).

**Untested Possibilities:**
- Whether **font** or **glyph** have hidden dependencies not observed here (e.g., on **runtime** or **screen**).
- Whether **text_ready** could be achieved via alternative installation orders (e.g., `font` → `text` → `glyph`).

**Alternative Explanations Preserved:**
- The failure during `install_raster` might stem from missing **layout** or **export** components (not tested here).
- The work order might have allowed submission after `text_ready` without installing `font` or `glyph`, but this is not supported by the observed steps.
