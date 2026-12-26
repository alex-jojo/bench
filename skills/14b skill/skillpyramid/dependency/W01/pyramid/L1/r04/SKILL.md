---
name: dependency-w01-r04
description: |
  Provisional Skill: Shaped Joint Production from Activated Joint
---

### Provisional Skill: Shaped Joint Production from Activated Joint

**Established Rules:**
- When the **target is to produce `output:shape_joint`** and the **`output:activate_joint`** is already present in starting_stock, **reuse the `direct-tool-execution` skill** to execute `shape_joint` directly, achieving the goal without requiring intermediate steps like `calibrate_bench`, `form_core`, or `treat_core`.

**Applicability:**
- This rule applies when the **activated joint** is pre-supplied and no other dependencies (e.g., calibration, core treatment) are explicitly required by the target. The trajectory confirms that `shape_joint` alone suffices for this specific target.

**Unresolved Cases:**
- **Untested Possibilities:** Whether `shape_joint` requires additional prerequisites not observed here (e.g., fixture calibration or core treatment) in other contexts. The evidence does not rule out such dependencies for different targets.
- **Ruled Out:** The need to perform `assemble_unit`, `tune_unit`, or `package_unit` for this specific target, as they were unused and irrelevant to the acceptance rule for `output:shape_joint`.

**Alternative Explanations Preserved:**
- The trajectory does not confirm whether `output:activate_joint` was produced via `activate_joint` (though implied by starting_stock). Other paths to `output:activate_joint` (e.g., external supply) remain plausible.

[reuse skill: direct-tool-execution | when: target is output:shape_joint and output:activate_joint is present | provides: direct execution of shape_joint]
