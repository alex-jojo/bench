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

<trajectory_skill id="CU02-R04">


### Skill: Font Installation and Submission Protocol  
**Supported Rules:**  
1. **Install Required Component First:** Install the `font_ready` component directly if it is the sole required output, as it is explicitly listed in the task.  
2. **Submit Immediately After Completion:** Once the required output (`font_ready`) is achieved, use `submit_installation` to finalize the task. Delaying submission may result in failure due to unmet prerequisites (e.g., missing dependencies for subsequent steps).  
3. **Avoid Unnecessary Installations:** Installing unrelated components (e.g., `pdf_ready`, `text_ready`) risks voiding the image if their prerequisites are unmet, as seen in the trajectory.  

**Applicability:**  
- Valid for tasks where the required output is a single component (e.g., `font_ready`).  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- The trajectory’s failure may stem from an untested assumption that `submit_installation` requires additional prerequisites (e.g., all components in `available_outputs` must be installed). However, the task explicitly required only `font_ready`, so submission should suffice.  

**Evidence Rules Out:**  
- Installing non-essential components (e.g., `pdf_ready`) after the required output is complete can trigger irreversible failures.  

**Preserved Alternatives:**  
- The task might have succeeded if `submit_installation` was called immediately after `install_font`, bypassing unnecessary steps.  
- The failure could also result from a system-specific prerequisite for submission not documented in the context.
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