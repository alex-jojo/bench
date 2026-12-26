---
name: dependency-cu10-cu10-r04
description: |
  Provisional Skill: Font Installation Prerequisites and Submission Timing
---

### Provisional Skill: Font Installation Prerequisites and Submission Timing

**Supported Rules:**
- **Font Installation Independence:** Installing `install_font` directly produces `font_ready` without requiring prior components beyond `runtime_ready` (already present in starting_stock). This was confirmed when `install_font` succeeded in Step 2, achieving the required output.
- **Submission Timing:** Once `font_ready` is achieved (Step 2), the task should be submitted immediately using `submit_installation` to avoid unnecessary actions that risk voiding the image. Delaying submission until Step 4 introduced an invalid dependency (PDF installation) that caused failure.

**Applicability:**
- This skill applies to work orders where `font_ready` is the sole required output and `runtime_ready` is preloaded. It emphasizes minimalism: install only the required component and submit immediately.

**Unresolved Cases:**
- **Untested Dependencies:** The trajectory does not confirm whether other components (e.g., `text_ready` or `glyph_ready`) have implicit dependencies on `font_ready` or vice versa. These could be tested in future tasks.
- **Prerequisite Ambiguity:** The failure in Step 4 (`install_pdf`) was due to a "missing_processing_prerequisite," but the specific missing component is unspecified. Further evidence is needed to identify this prerequisite.

**Observations:**
- The trajectory establishes that `install_font` is a valid, standalone step for achieving `font_ready`.
- The evidence rules out installing components with unmet prerequisites (e.g., `install_pdf` without its dependencies) as a safe practice.
