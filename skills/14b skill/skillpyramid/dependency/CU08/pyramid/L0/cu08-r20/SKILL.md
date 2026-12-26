---
name: dependency-cu08-cu08-r20
description: |
  Provisional Skill: Text Installation Prerequisites and Submission Timing
---

### Provisional Skill: Text Installation Prerequisites and Submission Timing

**Observed Rules and Applicability:**
- **Required Output Achievement:** The `text_ready` output is achieved by installing the `install_text` component **after** installing `install_glyph` and `install_font`. This sequence was confirmed in steps 1–3 of the trajectory, where `text_ready` became available in the `available_outputs` list.
- **Submission Timing:** Once `text_ready` is available (step 3), the work order **must be submitted immediately** using `submit_installation` to avoid unnecessary installations that risk voiding the image. The failure in step 4 (installing `raster`) occurred because the task was already complete, and further actions were invalid.

**Unresolved Cases:**
- **Prerequisite Dependencies:** While the trajectory shows `install_glyph` and `install_font` are installed before `install_text`, it is unclear if these are strict prerequisites or if `text_ready` could be achieved via alternative paths (e.g., skipping `glyph` or `font`). The evidence does not rule out such possibilities.
- **Resource Constraints:** The trajectory used 3 work units (steps 1–3) to achieve `text_ready`. Submitting immediately would have saved 10 remaining work units and avoided the irreversible failure in step 4.

**Alternative Explanations Preserved:**
- The failure in step 4 might have been avoided if the user had submitted after step 3, but the trajectory does not confirm whether `submit_installation` was attempted.
- The necessity of installing `glyph` and `font` before `text` is inferred from the sequence but not explicitly mandated by the public instructions. Other dependencies (e.g., `runtime_ready`) are confirmed as prerequisites.
