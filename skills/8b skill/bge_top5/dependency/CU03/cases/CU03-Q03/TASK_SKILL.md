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

<trajectory_skill id="CU03-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness  
**Supported Rules**:  
1. **Dependency Chain**: Install components in the order `runtime`, `glyph`, `font`, `text`, `layout`, `pdf` to ensure all prerequisites for `pdf_ready` are met. Each step adds a component to `available_outputs`, enabling subsequent installations.  
2. **Submission Trigger**: Once `pdf_ready` is installed, submit the installation to finalize the work order.  

**Observations**:  
- The trajectory confirms that installing components sequentially (as above) leads to `pdf_ready` and successful submission.  
- Each installation step increases `available_outputs` without voiding the image, indicating no irreversible failures.  
- The final submission was accepted, validating the sequence.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not test non-sequential installations (e.g., installing `pdf` before `layout`). While the current sequence works, other orders might also succeed, but this cannot be confirmed.  
- **Prerequisite Dependencies**: The rules do not explicitly state dependencies between components (e.g., whether `layout` requires `text`). The observed success may rely on implicit compatibility rather than enforced dependencies.  

**Caveats**:  
- A single successful trajectory does not prove this sequence is the only valid path.  
- Missing components (e.g., `export_ready`, `preview_ready`) were not required for `pdf_ready`, suggesting independence in some installations.  

**Actionable Guidance**:  
Prioritize installing components in the observed order to ensure `pdf_ready` is achieved efficiently. Verify availability of required outputs before proceeding to submission.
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

<trajectory_skill id="CU03-R14">


### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules**:  
1. **Install Print** (`install_print`) requires prior installation of **Glyph**, **Font**, and **Raster** components. These components are prerequisites for the Print installation to succeed.  
2. **Independent Installations**: Components like `install_pdf` are not required for the Print task and may fail if attempted without their own prerequisites (e.g., `layout_ready`, `text_ready`, or `pdf_ready` dependencies).  
3. **Resource Management**: Installing unnecessary components (e.g., `install_pdf`) consumes work units and calls, risking premature resource exhaustion.  

**Observations**:  
- The trajectory successfully installs `print_ready` after `glyph_ready`, `font_ready`, and `raster_ready`, aligning with the required output.  
- The failed `install_pdf` attempt (step 5) was triggered by a missing prerequisite, not the Print task itself, ruling out PDF as a required component for this workflow.  

**Unresolved Cases**:  
- **Untested Possibility**: Could `install_layout` or `install_text` be implicit prerequisites for Print? The evidence does not confirm or deny this, as the task succeeded without them.  
- **Alternative Explanation**: The failure of `install_pdf` might stem from a separate prerequisite (e.g., `layout_ready`), but this is not explicitly tied to the Print task.  

**Applicability**: This skill applies to workflows requiring `print_ready` where the dependencies `glyph_ready`, `font_ready`, and `raster_ready` are available. Avoid installing unrelated components (e.g., `pdf_ready`) unless their prerequisites are confirmed.
</trajectory_skill>