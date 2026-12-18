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

<trajectory_skill id="CU01-R14">


### Skill: Install Required Components for Print Readiness  
**Supported Rules**:  
1. **Install Print Component**: To achieve `print_ready`, explicitly install the `install_print` tool, as the required output directly depends on it.  
2. **Avoid Unnecessary Installations**: Installing components unrelated to the target output (e.g., `install_export`) risks prerequisite failures or resource waste.  
3. **Check Prerequisites**: Ensure all dependencies for a component are met before installation (e.g., `runtime_ready` is already present, but other components like `layout_ready` or `text_ready` may be required for `print_ready`).  

**Observations**:  
- The trajectory failed because `install_export` was attempted instead of `install_print`.  
- `export_ready` failed due to a "missing processing prerequisite," likely unrelated to the actual target output.  
- `print_ready` was never installed, despite the task requiring it.  

**Unresolved Cases**:  
- The exact prerequisites for `print_ready` are unspecified, leaving ambiguity about whether `layout_ready`, `text_ready`, or other components are required.  
- The failure of `install_export` does not conclusively rule out its validity in other contexts (e.g., if `export_ready` required a different dependency chain).  

**Alternative Explanations**:  
- The task might have succeeded if `install_print` was used instead of `install_export`.  
- The failure could stem from a missing prerequisite for `export_ready` (e.g., `layout_ready`), not the task's primary goal.  

**Applicability**: This skill applies when the required output is explicitly defined (e.g., `print_ready`) and the trajectory avoids installing unrelated components.
</trajectory_skill>