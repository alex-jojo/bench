---
name: dependency-cu03-cu03-r20
description: |
  Provisional Skill: Text Installation Dependency
---

### Provisional Skill: Text Installation Dependency

**Supported Rules:**
- **Text requires Font and Glyph:** The trajectory shows that installing `install_glyph` and `install_font` before `install_text` successfully produced `text_ready`. This suggests that Font and Glyph are prerequisites for Text.
- **Installation order matters:** Installing components with dependencies must precede their dependent components (e.g., Glyph and Font before Text).

**Applicability:**
- To achieve `text_ready`, ensure `font_ready` and `glyph_ready` are already installed. Reuse existing outputs (e.g., `runtime_ready` from starting stock) to avoid redundant work.

**Unresolved Cases:**
- **Screen's prerequisites:** The failed `install_screen` attempt indicates a missing prerequisite, but the specific dependency is unknown. It could require Text (which was already installed) or another untested component.
- **No universal rules:** A single trajectory cannot confirm or rule out dependencies for all components (e.g., whether Text requires Runtime or other components beyond Font/Glyph).

**Alternative Explanations:**
- The `missing_processing_prerequisite` error during `install_screen` might stem from an unlisted dependency (e.g., Layout or Raster) or a resource constraint (e.g., insufficient work units). However, the trajectory does not provide enough data to confirm this.
