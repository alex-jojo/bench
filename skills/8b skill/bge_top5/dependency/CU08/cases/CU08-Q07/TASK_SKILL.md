<trajectory_skill id="CU08-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  

**Supported Rules:**  
1. **Dependency Chain:** To achieve `export_ready`, a sequence of components must be installed in the order: `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export`. This order ensures all prerequisites for `export_ready` are met, even if the target output explicitly names only `export_ready`.  
2. **Submission Condition:** Submission requires all outputs (including those not explicitly named in `required_output`) to be ready. The `submit_installation` tool is triggered only when every output listed in `available_outputs` is complete.  

**Observations Establish:**  
- The trajectory demonstrates that installing `export_ready` depends on intermediate components (e.g., `layout`, `pdf`, `raster`) being installed first.  
- Each installation step incrementally adds outputs to `available_outputs`, with `export_ready` being the final component installed before submission.  
- The process score increases linearly with each step, suggesting that each installation contributes to the overall success, even if indirectly.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `pdf` before `layout`) might also work, but this example does not confirm or rule out such sequences.  
- The necessity of all intermediate components for `export_ready` is inferred from the trajectory but not explicitly stated in the rules.  

**Evidence Rules Out:**  
- Installing `export_ready` without prior components (e.g., skipping `layout` or `pdf`) would void the image, as the trajectory shows no such attempt.  
- Submitting before all outputs are ready (e.g., omitting `raster`) would fail, as the final step explicitly waits for all components.  

**Alternative Explanations:**  
- The sequence might reflect a hidden dependency graph (e.g., `export` requiring `pdf` for rendering).  
- The order could be arbitrary, with the trajectory coincidentally aligning with a valid path.  

This skill applies to workflows where `export_ready` is the target, but intermediate components are prerequisites. It does not generalize to cases where dependencies differ.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Provisional Skill: Export Installation Dependency

**Supported Rules:**  
- **Install Export** requires all prerequisites to be fulfilled before attempting installation.  
- **Prerequisites for Export** may include components like `layout_ready`, `pdf_ready`, or others not explicitly listed in the trajectory (e.g., `raster_ready`, `screen_ready`).  
- **Independent Installations** (e.g., `font_ready`, `text_ready`) do not satisfy Export's dependencies.  

**Applicability:**  
This rule applies when the target output is `export_ready`, and the available outputs do not include the required dependencies for Export. The trajectory demonstrates that installing `font` and `text` alone is insufficient.  

**Unresolved Cases:**  
- The exact prerequisites for `export_ready` are not explicitly stated in the evidence.  
- The failure could stem from missing components like `layout_ready` or `pdf_ready`, which are not tested here.  

**Observations:**  
- The installation of `export_ready` failed due to a `missing_processing_prerequisite` after installing `font` and `text`.  
- The system rules out that `font_ready` and `text_ready` alone are sufficient for Export.  

**Alternative Explanations:**  
- The Export component might depend on a hidden or unlisted prerequisite (e.g., `runtime_ready` was already present, but `layout_ready` was missing).  
- The failure could also result from a missing resource (e.g., work units) during the final installation step.  

**Action Guidance:**  
Before installing `export_ready`, verify the presence of all required dependencies (e.g., `layout_ready`, `pdf_ready`) and ensure sufficient work units are available. Use `inspect` to confirm available outputs and prerequisites.
</trajectory_skill>

<trajectory_skill id="CU08-R06">


### Provisional Skill: Dependency Verification for Print Installation  
**Supported Rules:**  
- **Prerequisite Check:** Installing the Print component requires unobserved prerequisites not fulfilled in this trajectory (e.g., Layout, Export, or other components).  
- **Order Sensitivity:** Components like Print may depend on prior installations (e.g., Layout or Export) not explicitly listed in the available outputs.  
- **Irreversible Failure:** Attempting to install Print without its prerequisites voids the image and ends the order, as observed in this case.  

**Applicability:**  
This rule applies when installing Print or similar components with unverified dependencies. The evidence rules out installing Print without its prerequisites, but does not confirm the exact dependencies (e.g., Layout or Export).  

**Unresolved Cases:**  
- The specific prerequisite(s) for Print are not identified in this trajectory.  
- Alternative explanations (e.g., missing components like Layout or Export) remain possible.  

**Observations:**  
- Steps 1–4 successfully installed Glyph, Font, Text, and Screen without prerequisites.  
- Step 5 failed due to a missing prerequisite, indicating Print’s dependencies were unmet.  
- The starting stock included only `runtime_ready`, and no other components were installed before Print.  

**Note:** This case does not establish a general "always" or "never" rule for Print installation but highlights the necessity of verifying dependencies before installation.
</trajectory_skill>

<trajectory_skill id="CU08-R08">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
- **Installation Order:** To achieve `layout_ready`, the components `glyph_ready`, `font_ready`, and `text_ready` must be installed first. This is evidenced by the trajectory's successful progression from `glyph` → `font` → `text` → `layout` installations, each producing a prerequisite for the next.  
- **Independent Operations:** Components like `screen_ready` and `export_ready` are optional and unrelated to the target `layout_ready`, as their installation (steps 5 and 6) occurred after the task’s required output was already fulfilled.  

**Unresolved Cases:**  
- **Export Failure:** The `install_export` step failed due to a `missing_processing_prerequisite`, but the specific missing component or dependency is not identified in the trajectory. This could stem from unobserved prerequisites (e.g., `raster_ready` or `preview_ready`) or an unrelated system constraint.  
- **Task Scope:** The trajectory included unnecessary installations (e.g., `screen`, `export`) beyond the required `layout_ready`, suggesting potential ambiguity in the task’s definition of "required_output."  

**Observations:**  
- The sequence `glyph → font → text → layout` was critical for success, as their installation enabled `layout_ready` without voiding the image.  
- The failure of `install_export` does not invalidate the earlier steps, as the task’s success hinges on `layout_ready`, not `export_ready`.  

**Alternative Explanations:**  
- The `export` failure might be due to a missing prerequisite (e.g., `pdf_ready` or `print_ready`) not installed in the trajectory.  
- The task’s `required_output` could have been misinterpreted, leading to extra installations that were not strictly necessary.  

This skill applies to workflows requiring sequential component installation, but it does not establish an absolute rule for all cases.
</trajectory_skill>

<trajectory_skill id="CU08-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rule**:  
To achieve `print_ready`, install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `raster`, and `print`. This order ensures all prerequisites are met before finalizing the `print_ready` output.  

**Observations**:  
- The trajectory demonstrates that installing these components sequentially (without skipping steps) leads to a successful submission (`process_score: 1.0`).  
- Each installation step adds a new output to `available_outputs`, confirming no missing prerequisites during the process.  
- The `print_ready` component is installed last, aligning with the required output.  

**Untested Possibility**:  
Alternative installation orders (e.g., omitting `raster` or rearranging `text`/`layout`) might still achieve `print_ready`, but this case does not validate or rule out such paths due to the single-example constraint.  

**Evidence Rules Out**:  
- Installing `print` without prior components (e.g., skipping `runtime` or `text`) would fail, as the trajectory shows `print_ready` depends on earlier installations.  
- Reusing uninstalled components or attempting to install a component already in `available_outputs` would void the image, as per the rules.  

**Preserved Alternatives**:  
- Other component sequences might work if dependencies are met, but this trajectory only confirms the specific order above.  
- The `submit_installation` step is valid only when all required outputs (including `print_ready`) are present.  

This skill applies to work orders requiring `print_ready` with no pre-existing components, but independent installations may reorder steps if dependencies are satisfied.
</trajectory_skill>