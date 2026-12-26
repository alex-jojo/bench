---
name: dependency-cu01-cu01-r16
description: |
  Provisional Skill: Dependency Resolution for Component Installation
---

### Provisional Skill: Dependency Resolution for Component Installation

**Observed Rules:**
- Installing a component (e.g., `install_pdf`) requires prerequisite components to be already installed. In this case, attempting `install_pdf` failed with a "missing_processing_prerequisite" error, indicating a dependency (likely `layout_ready` or `export_ready`, not present in available_outputs) was unmet.
- The required output (`raster_ready`) was achieved in step 4, but subsequent installations (e.g., `install_screen`, `install_pdf`) introduced unnecessary risks. The work order ended due to the irreversible failure of `install_pdf`.

**Applicability:**
- Always verify prerequisites for a component before installation. For example, `install_pdf` may depend on `layout_ready` or `export_ready`, which were never installed in this trajectory.
- Avoid installing components beyond the minimal set required for `required_output` (here, `raster_ready`). Installing extraneous components (e.g., `screen_ready`, `pdf_ready`) increases the risk of violating dependencies or exhausting work units.

**Unresolved Cases:**
- The exact prerequisites for `install_pdf` (or other components) are not explicitly documented in the tool descriptions. This trajectory only confirms that at least one prerequisite was missing, but does not rule out other possibilities (e.g., `runtime_ready` alone might not suffice for `pdf_ready`).
- Alternative explanations: The failure could stem from a missing resource (e.g., `base_worksheets`) or an invalid installation order unrelated to direct dependencies (e.g., `install_screen` interfering with `install_pdf`).

**Preserved Inputs/Operations:**
- `install_glyph`, `install_font`, `install_text`, and `install_raster` were valid and contributed to `raster_ready` without errors. Reuse these if required for similar tasks.
