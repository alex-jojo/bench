---
name: dependency-cu08-cu08-r04
description: |
  Provisional Skill: Font Installation Dependency
---

### Provisional Skill: Font Installation Dependency

**Supported Rules:**
- **Font Installation Validity:** Installing `install_font` successfully produces `font_ready` when `runtime_ready` is already present (as in starting_stock). This step is valid and contributes directly to the required output `font_ready`.
- **Irreversible Failure Condition:** Attempting to install a component with missing prerequisites (e.g., `install_pdf` without required dependencies) voids the work image and ends the order. This was observed when `install_pdf` failed due to `missing_processing_prerequisite`.

**Applicability:**
- **Confirmed Path:** The trajectory confirms that `install_font` can be executed safely after `runtime_ready` is available, fulfilling the task "Deliver the workstation with Font ready for use."
- **Unresolved Dependencies:** The failure of `install_pdf` highlights that other components may require untested prerequisites (e.g., `layout_ready`, `raster_ready`). These are not ruled out but remain unverified in this case.

**Alternative Explanations:**
- The `missing_processing_prerequisite` for `install_pdf` could stem from uninstalled dependencies (e.g., `layout`, `raster`) or a missing `runtime` update. However, since the task did not require `pdf_ready`, this remains an unresolved edge case for other workflows. 

**Observations:**
- Steps 1–3 (installing `glyph`, `font`, `text`) did not trigger voids, confirming independent legality of these installations when prerequisites are met.
- The terminal failure in Step 4 does not invalidate prior correct steps but underscores the need to avoid untested dependencies.
