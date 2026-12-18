<trajectory_skill id="CU03-R01">


### Provisional Skill: Export Installation Sequence  
**Supported Rules:**  
- **Install Export Directly:** The required output `export_ready` is achieved by installing the `install_export` tool, which produces `export_ready`.  
- **Independent Installations May Be Reordered:** The trajectory shows intermediate installations of unrelated components (`runtime`, `glyph`, `font`, etc.) before `export_ready`, but these are not prerequisites for `export_ready`. The order of installing non-dependent components is flexible.  
- **No Prerequisite for Export:** The evidence does not establish dependencies between `export_ready` and other components (e.g., `layout_ready`, `pdf_ready`). Installing `export` succeeds without requiring prior installations of these.  

**Observations:**  
- The `export_ready` output is produced in step 7, after installing other components, but no failure occurs.  
- The `submit_installation` step succeeds with all required outputs (`export_ready`) and other components, indicating they are not mandatory for the task.  

**Unresolved Cases:**  
- **Alternative Explanation:** The installation of non-`export` components might be part of a larger workflow (e.g., dependencies for other tasks), but the evidence does not confirm this.  
- **Untested Possibility:** It is possible that `export_ready` requires specific pre-installed components (e.g., `layout_ready`), but the trajectory’s success without them rules out this scenario for this instance.  

**Applicability:**  
This skill applies to work orders requiring `export_ready` as the sole output. If additional outputs are needed, intermediate installations may be required, but they are not mandated for `export_ready` alone.
</trajectory_skill>

<trajectory_skill id="CU03-R08">


### Provisional Skill: **Component Installation Order and Prerequisite Validation**

**Supported Rules:**  
1. **Install Only Required Components:** Install components explicitly needed for the target output (e.g., `layout_ready`). Avoid installing unrelated components (e.g., `raster_ready`, `preview_ready`) unless explicitly required by dependencies.  
2. **Sequential Dependency Enforcement:** Components must be installed in an order that satisfies prerequisites. For example, `layout_ready` depends on earlier components like `text_ready` and `glyph_ready` (observed in steps 1–4).  
3. **Prerequisite Validation Before Installation:** Installing a component with unmet prerequisites (e.g., `preview_ready` in step 6) voids the image and fails the task. Inspect `available_outputs` before installing to confirm all dependencies are met.  

**Applicability:**  
- Valid for work orders requiring specific outputs (e.g., `layout_ready`) with supplier-locked components.  
- Applicable when starting_stock includes pre-installed components (e.g., `runtime_ready`).  

**Unresolved Cases:**  
- **Alternative Explanation for Preview Failure:** The `preview_ready` installation failed due to a missing prerequisite (e.g., `pdf_ready` or `print_ready`), not explicitly stated in the trajectory. This suggests potential hidden dependencies not inferred from the given data.  
- **Resource Constraints:** The remaining work units (11 → 5) decreased with each installation, but the exact impact on the failure remains unclear.  

**Evidence Rules Out:**  
- Installing non-essential components (e.g., `raster_ready`, `preview_ready`) after the target output (`layout_ready`) is achieved can trigger irreversible failures.  

**Preserved Alternatives:**  
- The `preview_ready` failure might have been avoidable by prioritizing the target output and skipping optional components.  
- The trajectory does not confirm whether `layout_ready` could have been installed earlier without installing `text_ready` or `glyph_ready`, leaving ambiguity about dependency hierarchy.  

**Action Guidance:**  
Use `inspect` to verify `available_outputs` before installing, and prioritize the target output (`layout_ready`) while avoiding unnecessary installations to prevent voiding the image.
</trajectory_skill>

<trajectory_skill id="CU03-R11">


### Provisional Skill:  
**Install the Preview component after prerequisite components (Runtime, Font, Glyph, Raster, Screen) to achieve `preview_ready`.**  

### Observations:  
- The trajectory shows that installing `preview_ready` (step 6) was the final action before submission, which succeeded.  
- Prior steps installed `runtime_ready`, `font_ready`, `glyph_ready`, `raster_ready`, and `screen_ready` sequentially, suggesting these components may be prerequisites or dependencies for `preview_ready`.  
- The `required_output` (`preview_ready`) was explicitly targeted, and its installation was the penultimate step before submission.  

### Untested Possibilities:  
- **Alternative dependency orders**: The sequence of installing Runtime, Font, Glyph, etc., may not be strictly required. Other orders (e.g., installing Print or Export first) could also lead to success, but this is untested.  
- **Redundant components**: Some components (e.g., Raster, Screen) may not be strictly necessary for `preview_ready`, but their installation was included in the trajectory.  

### Evidence Rules Out:  
- **Installing `preview_ready` without prior components**: The trajectory does not show a case where `preview_ready` was installed before other components, and submission failed in such a scenario.  
- **Missing `preview_ready`**: The task would not have succeeded without installing `preview_ready`, as submission only occurred after its installation.  

### Resolved Cases:  
- **Single-step submission**: Submitting without installing `preview_ready` would fail, as confirmed by the trajectory’s success only after its installation.  
- **Component reuse**: Reusing already-installed components (e.g., `runtime_ready`) was allowed, as they were not reinstalled.  

### Applicability:  
This skill applies to tasks requiring `preview_ready` as the final output. It assumes that prerequisite components (Runtime, Font, Glyph, Raster, Screen) must be installed first, but their exact dependencies remain unresolved.
</trajectory_skill>

<trajectory_skill id="CU03-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `preview_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
- **Order Rule:** Components must be installed in an order that satisfies all dependencies for `preview_ready`.  
- **Void Rule:** Attempting to install `preview_ready` without meeting prerequisites voids the image and ends the order.  

**Observations:**  
- The trajectory failed at step 4 when installing `preview_ready`, citing a `missing_processing_prerequisite`.  
- Available outputs before failure included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` (but not `layout_ready`, `print_ready`, or `export_ready`).  
- The starting stock only included `runtime_ready`, implying other components (e.g., `layout`, `print`, or `export`) were not pre-supplied.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact prerequisite for `preview_ready` is unknown (could be `layout`, `print`, or another component).  
- **Evidence Rules Out:** The existing components (`font`, `glyph`, `text`, `runtime`) alone are insufficient for `preview_ready`.  

**Alternative Explanations:**  
1. `preview_ready` might depend on `layout_ready` (not installed in the trajectory).  
2. `preview_ready` could require `print_ready` or `export_ready` (also not installed).  
3. A missing prerequisite could be a non-listed component (e.g., a hidden dependency).  

**Action Guidance:**  
- Always inspect available outputs and prerequisites before installing `preview_ready`.  
- Prioritize installing potential dependencies (e.g., `layout`, `print`, or `export`) before attempting `preview_ready`.  
- Avoid installing `preview_ready` unless all prerequisites are confirmed.
</trajectory_skill>

<trajectory_skill id="CU03-R13">


### Provisional Skill: Component Installation Sequence for Print Readiness

**Supported Rules:**  
1. **Required Output Priority:** Install the `print_ready` component directly if it is the sole required output, as it was in this case.  
2. **Independent Installations:** Reorder installations of independent components (e.g., `runtime`, `glyph`, `font`, `raster`) as needed, since their dependencies are not explicitly defined in the trajectory.  
3. **Submission Condition:** Submit only after all required outputs (e.g., `print_ready`) are installed, regardless of other components.  

**Applicability:**  
- Valid for work orders where the required output is explicitly listed (e.g., `print_ready`) and no explicit dependencies exist between components.  
- Applicable when the starting state has no pre-installed components (`starting_stock` is empty).  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not clarify whether components like `font_ready` or `raster_ready` are prerequisites for `print_ready`. While their installation was part of the successful sequence, this could be coincidental or based on unobserved rules.  
- **Order Flexibility:** The observed sequence (runtime → glyph → font → raster → print) worked, but other orders (e.g., installing `print` first) may also succeed. This remains untested.  

**Evidence-Ruled Out:**  
- Installing redundant components (e.g., `export_ready`, `layout_ready`) is unnecessary if the required output is `print_ready`. Their inclusion in the trajectory was likely part of a broader workflow not tied to the specific task.  

**Alternative Explanations:**  
- The success could depend on implicit rules (e.g., `print` requiring `runtime` for functionality), though this is not explicitly stated.  
- The order might align with supplier-locked release dependencies, but this is unverified.  

**Conclusion:**  
The observed sequence demonstrates that installing the required output (`print_ready`) and other components in any order (as long as they are unlocked) achieves success. However, dependencies or optimal sequences remain unconfirmed.
</trajectory_skill>