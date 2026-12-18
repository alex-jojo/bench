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

<trajectory_skill id="CU02-R10">


### Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Installing `pdf_ready` requires prerequisite components (e.g., `layout_ready`, `text_ready`, or `font_ready`) to be installed first.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image and ends the order.  
- **Resource Management**: Work units are consumed per installation attempt; prioritize critical dependencies to avoid premature failure.  

**Applicability**:  
- Valid if `pdf_ready` installation fails due to unmet dependencies (e.g., missing `layout_ready` or `text_ready`).  
- Irrelevant if `pdf_ready` is installed without prerequisites, but this case rules out such a scenario.  

**Unresolved Cases**:  
- **Ambiguity in Prerequisites**: The trajectory does not specify which exact component(s) are required for `pdf_ready`. Alternative explanations include missing `layout`, `text`, or `font` components.  
- **Work Unit Limits**: The order ended with 8 work units remaining, suggesting resource constraints may have prevented installing prerequisites.  

**Observations**:  
- `install_pdf` failed with `missing_processing_prerequisite` after installing `glyph` and `raster` but not `layout`, `text`, or `font`.  
- `runtime_ready` was present from starting stock but insufficient for PDF installation.  

**Conclusion**:  
The failure confirms that `pdf_ready` cannot be installed without its prerequisites. Future tasks must verify dependencies (e.g., `layout_ready`, `text_ready`) before attempting `install_pdf`.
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