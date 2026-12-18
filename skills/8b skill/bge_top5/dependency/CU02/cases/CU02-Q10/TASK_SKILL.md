<trajectory_skill id="CU02-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`. This order ensures prerequisites are met for subsequent installations.  
2. **Prerequisite Validation:** Each installation step must check if the component is missing and not already ready (e.g., `runtime_ready` is added before `glyph_ready`).  
3. **Final Submission:** Once `export_ready` is installed, submit the image only if all required outputs (e.g., `font_ready`, `layout_ready`, etc.) are present.  

**Observations Establish:**  
- The trajectory successfully installs all components without irreversible failures, confirming the sequence is valid for this case.  
- The `export_ready` component is installed last, aligning with the target output, and submission succeeds when all dependencies are fulfilled.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `export` before `pdf`) may or may not work. This case does not rule out such possibilities.  
- The necessity of installing all components (e.g., `runtime`, `font`, `text`) before `export` is implied by the success of this path but not universally proven.  

**Unresolved Cases:**  
- Whether missing components (e.g., skipping `layout`) would invalidate the workflow.  
- Whether the sequence could be reordered while maintaining dependencies (e.g., `layout` before `pdf`).  

**Applicability:**  
This skill applies to work orders requiring `export_ready` as the final output, assuming component dependencies are linear and prerequisites must be installed in the observed order.
</trajectory_skill>

<trajectory_skill id="CU02-R06">


### Provisional Skill: Glyph Installation Dependency and Preview Failure Analysis

**Supported Rules:**  
1. **Glyph Installation**: Installing `glyph_ready` is feasible when `runtime_ready` is already present in the starting stock. This aligns with the observed success of `install_glyph` in step 1, which produced `glyph_ready` without prerequisite failures.  
2. **Preview Prerequisite Failure**: The failure of `install_preview` (step 5) indicates a missing processing prerequisite, likely tied to unmet dependencies (e.g., `layout_ready`, `text_ready`, or other components not explicitly listed in the trajectory). This rules out the possibility of installing `preview_ready` in this instance without additional steps.  

**Applicability:**  
- **Glyph Installation**: Valid for work orders requiring `glyph_ready` with `runtime_ready` pre-installed.  
- **Preview Installation**: Requires unobserved prerequisites (e.g., `layout_ready` or `pdf_ready`) not addressed in this trajectory.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unspecified, leaving alternative explanations (e.g., missing `layout_ready`, insufficient work units, or unlisted dependencies).  
- The failure does not definitively rule out Preview installation in other contexts where prerequisites are met.  

**Caveats:**  
- A single example (this trajectory) cannot establish universal rules. For instance, `preview_ready` might succeed in other cases with different starting stocks or resource allocations.  
- The trajectory’s outcome (`missing_processing_prerequisite`) does not invalidate the possibility of independent installations (e.g., `font_ready` or `text_ready`) being added without affecting Preview.  

**Observation Summary:**  
- `glyph_ready` was successfully installed via `install_glyph` with `runtime_ready` present.  
- `install_preview` failed due to unmet prerequisites, highlighting potential dependency gaps.  
- Independent installations (e.g., `font_ready`, `text_ready`) proceeded without conflicts.
</trajectory_skill>

<trajectory_skill id="CU02-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness

**Supported Rules:**  
1. **Component Installation Order:** Install components in any order, provided the required output (`preview_ready`) is achieved before submission.  
2. **Prerequisite Independence:** Independent installations (e.g., `runtime`, `font`, `screen`) do not inherently depend on one another, as their installation sequence does not affect the final outcome in this case.  
3. **Submission Trigger:** Submit once `preview_ready` is present in `available_outputs`, regardless of other installed components.  

**Observations:**  
- The trajectory installs `preview_ready` as the final step, confirming it is the required output.  
- All intermediate installations (e.g., `runtime`, `font`, `screen`) are completed before `preview_ready`, but their inclusion does not appear to be strictly necessary for the task success.  
- The submission succeeds after `preview_ready` is available, validating that the required output is the sole criterion for completion.  

**Untested Possibility:**  
- Other workflows might require additional components (e.g., `layout`, `text`) for `preview_ready` in different contexts. This case does not confirm or deny such dependencies.  

**Evidence Rules Out:**  
- Installing redundant components (e.g., `runtime`, `font`) does not invalidate the task; the system accepts the submission regardless of extra installations.  
- No irreversible failures occurred, indicating no mandatory dependencies were violated.  

**Alternative Explanations:**  
- The task may implicitly require all components listed in `available_outputs` (e.g., `font_ready`, `screen_ready`) for a complete workstation, even though the required output is only `preview_ready`.  
- The order of installation might influence resource allocation (e.g., work units), but this is not explicitly tied to the success of the task in this instance.  

**Applicability:**  
This skill applies to tasks where the required output is explicitly defined (e.g., `preview_ready`), and the system accepts submissions once that output is present. It does not generalize to cases where dependencies or additional components are mandated.
</trajectory_skill>

<trajectory_skill id="CU02-R12">


### Provisional Skill: Preview Installation Dependency

**Supported Rules:**  
- **Preview Installation Prerequisite:** The `install_preview` tool requires at least one additional component (e.g., `layout_ready`, `text_ready`, or others) to be installed before execution. This is inferred from the failure of `install_preview` in the trajectory, which occurred despite prior installations of `font_ready`, `glyph_ready`, `text_ready`, and `runtime_ready`.  
- **Component Reuse:** Reuse existing outputs (e.g., `runtime_ready` from starting_stock) to avoid redundant installations.  

**Applicability:**  
- This rule applies when the target output is `preview_ready` and the trajectory includes an attempt to install `preview_ready` after installing `font`, `glyph`, and `text` components.  
- It is relevant in cases where the required output depends on untested prerequisites not explicitly listed in the tool descriptions.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `pdf_ready`, or another component) is unknown. The failure could stem from a missing dependency not yet identified.  
- **Evidence Rules Out:** The trajectory confirms that installing `preview_ready` without additional components (beyond `font`, `glyph`, `text`, and `runtime`) results in a `missing_processing_prerequisite` error.  

**Preserved Alternatives:**  
- The failure might be due to a missing component (e.g., `layout_ready`) or an unlisted dependency (e.g., a system-level requirement).  
- The `install_preview` tool may require a specific sequence or combination of components not observed in this instance.  

**Action Guidance:**  
- Before attempting `install_preview`, verify the presence of all potential prerequisites (e.g., `layout_ready`, `text_ready`, or others) via `inspect`.  
- Avoid installing `preview_ready` unless the prerequisite is confirmed.  

This skill emphasizes the need to validate dependencies explicitly, as the current tool descriptions do not specify all required inputs for `preview_ready`.
</trajectory_skill>

<trajectory_skill id="CU02-R14">


### Provisional Skill: Targeted Component Installation with Prerequisite Validation

**Supported Rules:**  
1. **Install Only Required Components:** Focus on installing components explicitly needed for the `required_output` (e.g., `print_ready`). Avoid installing unrelated components (e.g., `preview_ready`) unless explicitly required by dependencies.  
2. **Prerequisite Validation:** Ensure all prerequisites for a component are met before installation. Installing a component with missing prerequisites voids the image and ends the order.  
3. **Reuse Supplied Outputs:** Leverage `starting_stock` (e.g., `runtime_ready`) to avoid redundant installations.  

**Applicability:**  
- Valid for work orders where the `required_output` is explicitly defined (e.g., `print_ready`).  
- Applicable when `starting_stock` includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Untested Possibility:** Could installing intermediate components (e.g., `preview_ready`) indirectly enable the required output (e.g., `print_ready`)? The evidence does not confirm or refute this.  
- **Evidence Rules Out:** Installing `preview_ready` was unnecessary for the task, as the failure occurred during its installation, and the required output (`print_ready`) was never installed.  

**Observations:**  
- The trajectory installed `glyph`, `raster`, `font`, and `text` components, which were not prerequisites for `print_ready`.  
- The failed `preview` installation highlighted the risk of installing non-essential components, which may consume work units and obscure the path to the required output.  
- The absence of `print_ready` in the final available outputs directly caused the task failure.  

**Preserved Alternatives:**  
- The sequence of installing non-essential components (e.g., `glyph`, `raster`) might have been a distraction from the critical step of installing `print_ready`.  
- The failure to validate prerequisites for `preview` (e.g., missing dependencies) could have been avoided with prior inspection.  

**Recommendation:** Prioritize the required output (`print_ready`) directly, validate its prerequisites, and avoid installing components unrelated to the task.
</trajectory_skill>