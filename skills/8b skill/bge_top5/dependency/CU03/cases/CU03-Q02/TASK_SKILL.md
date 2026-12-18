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

<trajectory_skill id="CU03-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Check:** Installing `export_ready` requires all prerequisite components to be fully installed and available.  
- **Order Sensitivity:** Components must be installed in a sequence that satisfies dependencies (e.g., `layout_ready`, `text_ready`, or others not explicitly listed in this case).  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, necessitating restarts.  

**Observations:**  
- The trajectory failed when attempting `install_export` after installing `glyph_ready`, `font_ready`, and `runtime_ready`. The failure cited "missing_processing_prerequisite," indicating a dependency gap.  
- The starting stock included `runtime_ready`, but this alone was insufficient for `export_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** The exact missing prerequisite (e.g., `layout_ready`, `text_ready`, or another component) remains unidentified.  
- **Rule Limitation:** This case does not establish an "always" or "never" rule for `export_ready` dependencies, as alternative configurations may succeed.  

**Action Guidance:**  
- Inspect available outputs before installing `export_ready` to confirm all required components are present.  
- Reorder installations to address unresolved dependencies if the task is restarted.  

**Caveat:** This skill applies to the observed failure scenario but does not rule out other valid configurations where additional components (e.g., `layout_ready`) might suffice.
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