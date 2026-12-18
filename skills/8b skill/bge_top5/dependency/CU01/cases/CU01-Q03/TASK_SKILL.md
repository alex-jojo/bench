<trajectory_skill id="CU01-R04">


### Provisional Skill: Component Prerequisite Dependency Management  
**Supported Rules:**  
1. **Prerequisite Validation:** Install components only after confirming all required prerequisites are met. Installing a component without its dependencies voids the image and ends the order.  
2. **Order Sensitivity:** The sequence of installations affects success. Installing non-essential components (e.g., `install_pdf`) after achieving the required output (e.g., `font_ready`) may introduce unmet dependencies, leading to failure.  
3. **Independent Installations:** Legal installations (e.g., `install_glyph`, `install_font`) can be reordered if their dependencies are satisfied, but experimental steps (e.g., `install_pdf`) risk voiding the image if prerequisites are missing.  

**Observations:**  
- The trajectory achieved `font_ready` (step 2) but failed at step 4 when attempting `install_pdf`, citing a `missing_processing_prerequisite`.  
- The available outputs after step 3 included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but no dependencies for `pdf_ready` were installed.  
- The failure rules out the possibility that `install_pdf` could be installed without prerequisites, as the system explicitly voided the candidate.  

**Unresolved Cases:**  
- The specific prerequisite for `pdf_ready` (e.g., `layout_ready`, `export_ready`, or another component) is not identified in the evidence.  
- The necessity of installing `install_text` after `install_font` remains untested, as the required output was already achieved.  

**Alternative Explanations:**  
- The `install_pdf` failure might stem from an implicit dependency (e.g., `layout_ready`) not listed in the tool descriptions.  
- The `text_ready` installation could have been redundant, but its inclusion did not affect the failure, suggesting it was unrelated to the prerequisite issue.  

**Applicability:**  
This skill applies to workflows requiring precise dependency tracking. It does not establish a universal rule for all components but highlights the criticality of prerequisite validation in installation sequences.
</trajectory_skill>

<trajectory_skill id="CU01-R06">


### Provisional Skill: Dependency Validation for Preview Installation  
**Supported Rules:**  
1. **Prerequisite Check:** Installing `preview_ready` requires prior installation of components not explicitly listed in the starting stock or earlier steps (e.g., `layout_ready`, `print_ready`, or `export_ready`).  
2. **Order Sensitivity:** Independent installations (e.g., `font_ready`, `text_ready`) do not fulfill dependencies for `preview_ready`, which failed due to a missing prerequisite.  
3. **Void Risk:** Installing `preview_ready` without its dependencies permanently voids the image, as observed in step 5.  

**Applicability:**  
- Valid for work orders requiring `preview_ready` where starting_stock does not include its dependencies.  
- Applicable when `preview_ready` is installed after components like `layout_ready` or `print_ready` (untested, but inferred from failure).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is unspecified in the tools, leaving alternative explanations (e.g., `layout_ready` vs. `export_ready`).  
- The failure does not confirm or deny whether `preview_ready` depends on components outside the listed tools (e.g., external libraries).  

**Observations:**  
- Steps 1–4 installed `glyph_ready`, `raster_ready`, `font_ready`, and `text_ready` without voiding the image.  
- Step 5’s failure confirms that `preview_ready` cannot be installed without its prerequisites, but does not identify them.  
- The remaining calls and work units decreased as expected for valid installations, reinforcing that the failure was due to a prerequisite gap, not resource exhaustion.  

**Caveat:** A single failure does not establish a universal rule. `preview_ready` may require specific components (e.g., `layout_ready`) not installed in this case, but this remains untested.
</trajectory_skill>

<trajectory_skill id="CU01-R07">


### Skill: Layout Installation for Target Output  
**Supported Rules:**  
1. **Direct Installation:** Installing the `install_layout` tool directly produces `layout_ready`, fulfilling the required output for the task.  
2. **Sequential Dependencies:** Components installed prior to `layout_ready` (e.g., `runtime`, `glyph`, `font`, `text`) are non-essential for the final submission but may be part of a valid installation sequence.  
3. **Submission Condition:** Submission is valid only when `layout_ready` is present in `available_outputs`, confirmed by the terminal observation of `publication_accepted`.  

**Observations:**  
- The trajectory demonstrates that installing `layout_ready` directly achieves the task goal without requiring additional dependencies (e.g., `export_ready` or `pdf_ready`).  
- The order of prior installations (e.g., `runtime`, `glyph`, etc.) does not affect the success of the final submission, as the task only requires `layout_ready`.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out scenarios where other components (e.g., `preview_ready`, `print_ready`) might be required for different work orders.  
- **Prerequisite Conflicts:** While no failures occurred in this case, installing `layout_ready` without prior components (e.g., `text_ready`) could theoretically void the image, but this was not tested here.  

**Applicability:**  
This skill applies to work orders explicitly requiring `layout_ready` as the sole target output. For tasks with additional dependencies, further analysis of `available_outputs` and `starting_stock` is necessary.
</trajectory_skill>

<trajectory_skill id="CU01-R09">


### Provisional Skill: Sequential Installation for PDF Readiness  
**Supported Rules**:  
1. **Required Output Priority**: The `pdf_ready` component must be installed last to satisfy the task's target ("Deliver the workstation with PDF ready for use"). This aligns with the observed trajectory where `install_pdf` is the final action before submission.  
2. **Component Independence**: Independent installations (e.g., `runtime`, `glyph`, `font`, `text`, `layout`) can be reordered, as the example’s sequence is not the only valid path. The trajectory’s success demonstrates that installing these components in any order (provided prerequisites are met) may work.  
3. **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image. The trajectory avoids this by incrementally adding components (e.g., `runtime_ready`, `glyph_ready`, etc.) without overlap.  

**Unresolved Cases**:  
- **Dependency Ambiguity**: The trajectory assumes no explicit dependencies between components (e.g., `layout` does not require `text` or `font`). However, the example’s order may reflect implicit dependencies (e.g., `layout` needing `text` for rendering). This remains untested.  
- **Alternative Sequences**: While the example installs components sequentially, other orders (e.g., `install_font` before `install_glyph`) could also work if components are truly independent. This is not ruled out by the evidence.  

**Observations**:  
- The trajectory’s success confirms that installing `pdf_ready` last and reusing prior outputs (e.g., `font_ready`, `layout_ready`) achieves the goal.  
- No irreversible failures occurred, and all steps preserved the image until submission.  

**Caveats**:  
- A single successful trajectory does not establish "always" or "never" rules. For example, `layout_ready` might require `text_ready` in other contexts, but this is not confirmed here.  
- The example’s order is one valid path, but alternative sequences are permissible under the rules.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


### Provisional Skill: Print Installation Dependency Sequence  
**Supported Rules:**  
- **Installation Order:** To achieve `print_ready`, install `runtime_ready`, `glyph_ready`, and `raster_ready` prior to `print_ready`. This sequence was validated in the observed trajectory.  
- **Independent Installations:** Components like `runtime`, `glyph`, and `raster` may be installed in any order relative to each other, as the example trajectory reordered them without failure.  
- **Submission Condition:** `print_ready` is the sole required output; other components (e.g., `font_ready`, `layout_ready`) are optional and do not affect task success.  

**Applicability:**  
- Valid for work orders requiring `print_ready` with no explicit prerequisite constraints.  
- Assumes `runtime`, `glyph`, and `raster` are prerequisites for `print` based on the observed success.  

**Unresolved Cases:**  
- **Alternative Dependencies:** Could `print_ready` depend on other components (e.g., `text_ready` or `preview_ready`) not tested here? The evidence does not rule this out.  
- **Order Flexibility:** Could `print_ready` be installed before `runtime` or `glyph` in other scenarios? The example does not confirm or deny this.  

**Observations:**  
- The trajectory successfully installed `print_ready` after `runtime`, `glyph`, and `raster`, with no irreversible failures.  
- No work units were exhausted, and submission was accepted, confirming the sequence’s validity in this context.  

**Note:** This skill is provisional and applies only to the observed conditions. Other installation orders or dependencies remain possible but untested.
</trajectory_skill>