<trajectory_skill id="CU01-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rule:**  
To achieve `export_ready`, install the following components in this order: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, and finally `export`. This sequence ensures all prerequisites are met before finalizing the export component.  

**Applicability:**  
This rule applies to work orders requiring `export_ready` as the target output, where the starting state has no pre-installed components. The observed trajectory demonstrates that installing components sequentially fulfills dependencies implicitly.  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out other installation sequences (e.g., installing `pdf` before `layout`) if dependencies are satisfied. The success of this trajectory does not confirm this is the only valid path.  
- **Implicit Dependencies:** The rule assumes all listed components (`runtime`, `glyph`, etc.) are prerequisites for `export`. This may not hold universally; other work orders might require different subsets.  

**Observations:**  
- Each step added a new component to `available_outputs`, with `export_ready` installed last.  
- The final submission succeeded, validating the sequence.  
- No irreversible failures occurred, but the trajectory does not test parallel or reordered installations.  

**Caveat:**  
This skill is provisional. A single successful example cannot establish universal rules. Other work orders may require different dependencies or orders.
</trajectory_skill>

<trajectory_skill id="CU01-R02">


### Skill: Export Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `export_ready` requires prerequisite components (e.g., `layout_ready`, `text_ready`, or `runtime_ready`) to be installed first.  
- **Single-Use Constraint**: Installing a component that is already ready or missing prerequisites voids the image and ends the order.  

**Applicability**:  
- Applies when `export_ready` is the target output.  
- Requires checking `available_outputs` via `inspect` to confirm prerequisites are met before calling `install_export`.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisites for `export_ready` (e.g., `layout_ready` or `text_ready`) are not explicitly defined in the evidence.  
- **Evidence Rules Out**: Installing `export_ready` without `runtime_ready` (already present in starting stock) was insufficient, indicating additional dependencies.  

**Observations**:  
- The trajectory failed at `install_export` due to a "missing_processing_prerequisite" error, despite `runtime_ready` being available.  
- `glyph_ready` and `raster_ready` were installed but did not satisfy the export dependency.  

**Preserved Alternatives**:  
- The missing prerequisite could be `layout_ready`, `text_ready`, or another component not installed in the trajectory.  
- The failure could also stem from an unlisted dependency or a rule violation (e.g., incorrect installation order).  

**Action Guidance**:  
- Always inspect `available_outputs` before installing `export_ready`.  
- Ensure all potential prerequisites (e.g., `layout_ready`, `text_ready`) are installed to avoid voiding the image.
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

<trajectory_skill id="CU01-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Dependency Chain**: Preview installation requires components not explicitly listed in the trajectory (e.g., `layout_ready`, `export_ready`, or `screen_ready`).  
- **Prerequisite Validation**: Installing `preview_ready` fails if critical dependencies (e.g., layout, export, or screen components) are missing, even if text, font, and glyph are present.  
- **Order Independence**: Independent installations may be reordered, but prerequisites must be fulfilled before attempting `preview_install`.  

**Observations**:  
- The trajectory installs `glyph`, `font`, and `text` successfully, but `preview_install` fails with a `missing_processing_prerequisite` error.  
- The starting stock includes `runtime_ready`, but this alone does not satisfy `preview`'s requirements.  
- The failure rules out the possibility of installing `preview_ready` without additional components (e.g., `layout_ready` or `export_ready`).  

**Unresolved Cases**:  
- **Untested Possibility**: The exact missing prerequisite for `preview_install` could be `layout_ready`, `export_ready`, or another component not installed in the trajectory.  
- **Alternative Explanation**: The failure might stem from an unmet resource constraint (e.g., insufficient work units) rather than a missing component, though the error explicitly cites a prerequisite issue.  

**Applicability**: This skill applies to workflows requiring `preview_ready` where dependencies beyond text, font, and glyph are necessary. Always verify available outputs before attempting `preview_install`.
</trajectory_skill>