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

<trajectory_skill id="CU02-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `install_export` requires prerequisite components to be installed first. Missing prerequisites cause irreversible failure (e.g., `candidate_void`).  
- **Prerequisite Identification:** The failure in `install_export` (step 4) indicates a missing dependency, but the specific component(s) are not explicitly stated in the trajectory.  
- **Resource Management:** Installing components like `glyph_ready` or `raster_ready` does not satisfy the dependency for `export_ready`, as evidenced by the failed attempt.  

**Observations:**  
- The trajectory confirms that `install_export` fails when prerequisites are unmet (e.g., `missing_processing_prerequisite`).  
- `runtime_ready` (from starting stock) and `glyph_ready`, `raster_ready` (installed steps 1–3) are present but insufficient for `export_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `install_export` (e.g., `layout_ready`, `pdf_ready`, or others) is unknown.  
- **Rule Exclusion:** The failure rules out that `glyph_ready` or `raster_ready` alone satisfy the dependency for `export_ready`.  

**Alternative Explanations:**  
- The dependency might involve a combination of components (e.g., `layout_ready` and `font_ready`).  
- The prerequisite could be an implicit system requirement not listed in the tools (e.g., a base component not explicitly installed).  

**Applicability:** This skill applies to workflows requiring `export_ready`, emphasizing the need to verify dependencies before installation.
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

<trajectory_skill id="CU02-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence `runtime → glyph → font → text → layout → pdf` to ensure prerequisites are met before installing PDF. This order aligns with the observed success in the trajectory.  
2. **Submission Condition:** Submit only when `pdf_ready` is in `available_outputs` and all required outputs are fulfilled.  

**Applicability:**  
- Valid for work orders requiring `pdf_ready` as the final output, assuming component dependencies mirror the observed sequence.  
- Reusable for similar tasks with analogous dependency chains.  

**Unresolved Cases:**  
- **Alternative Orders:** Other installation sequences (e.g., omitting `runtime` or rearranging `font/text/layout`) might work if dependencies are explicitly satisfied, but this example does not test such possibilities.  
- **Irreversible Failures:** The trajectory shows no failures, so scenarios with missing prerequisites or resource exhaustion are untested.  

**Evidence Rules Out:**  
- Installing `pdf` before `runtime`, `font`, or `layout` would violate the observed dependency chain.  
- Submitting prematurely (before `pdf_ready`) would fail, as confirmed by the irreversible failure mechanism.  

**Preserved Alternatives:**  
- Independent installations (e.g., `preview` or `export`) may be added without disrupting the sequence, as they are not explicitly tied to the PDF workflow.  
- Work unit constraints (e.g., 11 units in this case) could affect the number of steps, but the trajectory’s success does not generalize to all resource configurations.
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