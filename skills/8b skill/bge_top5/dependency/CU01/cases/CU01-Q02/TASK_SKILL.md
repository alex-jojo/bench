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

<trajectory_skill id="CU01-R05">


### Provisional Skill: Glyph Installation via Direct Component Activation

**Supported Rules:**  
1. **Direct Installation of Required Output:** The required output (`glyph_ready`) can be achieved by installing its corresponding component (`install_glyph`) directly, without prior installation of other components.  
2. **Independent Installation Order:** Components not explicitly dependent on the required output (e.g., `runtime_ready`) can be installed in any order, as their installation does not interfere with the success of the required output.  
3. **Validation via Inspection:** Use `inspect` to confirm component readiness and track progress, ensuring no redundant or conflicting installations.  
4. **Submission Condition:** Submit the installation only after all required outputs are ready, as confirmed by `inspect`.  

**Applicability:**  
This skill applies to work orders where the required output is a single component (e.g., `glyph_ready`) and no explicit dependencies exist between components. It assumes that installing non-essential components (e.g., `runtime_ready`) does not invalidate the installation sequence.  

**Unresolved Cases:**  
- **Dependencies:** If a component requires another (e.g., `glyph_ready` depends on `runtime_ready`), the observed order may not be valid. Further evidence is needed to confirm dependencies.  
- **Resource Constraints:** The example used 1 work unit for `install_runtime` and 1 for `install_glyph`, but resource limits could affect installation order in other scenarios.  

**Observations:**  
- The trajectory successfully achieved `glyph_ready` by installing `install_glyph` after `install_runtime`, but `runtime_ready` was not a prerequisite for `glyph_ready`.  
- The `inspect` step confirmed component readiness, validating the installation sequence.  
- Submission succeeded only after all required outputs were available, aligning with the rule to submit when ready.  

**Alternative Explanations:**  
- The installation of `runtime_ready` might have been a coincidence or part of a broader system requirement not captured in the trajectory.  
- The absence of dependency errors suggests that the order of independent installations is flexible.  

This skill is valid for scenarios where the required output is standalone, but it does not generalize to cases with explicit dependencies or resource constraints.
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

<trajectory_skill id="CU01-R08">


### Provisional Skill: **Install Required Components in Sequential Order Without Unnecessary Additions**

#### **Supported Rules**  
1. **Dependency Chain**: Install components in the order dictated by their prerequisites. For example, `layout_ready` may depend on `text_ready`, `glyph_ready`, and `font_ready` (as seen in the trajectory).  
2. **Avoid Redundant Installations**: Only install components explicitly required by the `required_output` (e.g., `layout_ready` in this case). Installing unrelated components (e.g., `preview_ready`, `raster_ready`) risks triggering failures due to missing prerequisites.  
3. **Single-Use Constraint**: Installing a component that is already present or installing with missing prerequisites voids the image. This applies to all tools, including `install_preview`.  

#### **Observations**  
- **Successful Steps**: Installing `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` sequentially worked, indicating these components are independent or have implicit dependencies.  
- **Failed Step**: Installing `preview_ready` failed due to a **missing prerequisite** (likely `raster_ready` or another component not yet installed). This rules out the possibility that `preview_ready` can be installed without its dependencies.  
- **Unresolved Case**: The trajectory included `install_raster` before `install_preview`, but `preview_ready` still failed. This suggests `raster_ready` alone is insufficient for `preview_ready`, or another prerequisite (e.g., `export_ready`, `screen_ready`) was missing.  

#### **Untested Possibilities**  
- **Alternative Dependencies**: `preview_ready` might require components not installed (e.g., `export_ready`, `screen_ready`, or a combination of `raster_ready` and `layout_ready`).  
- **Order Sensitivity**: The sequence of installing `raster_ready` before `preview_ready` might not align with the actual dependency hierarchy.  

#### **Applicability**  
This skill applies to work orders where the `required_output` is explicitly defined (e.g., `layout_ready`). It ensures minimal calls by avoiding unnecessary installations and adhering to prerequisite chains.  

#### **Caveats**  
- A single trajectory cannot confirm whether `preview_ready` requires additional components.  
- The failure of `install_preview` does not invalidate prior steps (e.g., `layout_ready` was successfully installed).  
- The skill assumes that the `required_output` is the sole target; deviations (e.g., installing `preview_ready`) may introduce risks.
</trajectory_skill>