<trajectory_skill id="CU09-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
1. **Dependency Chain:** Installing components in the observed order (runtime → glyph → font → layout → pdf → export) ensures all prerequisites for `export_ready` are met. This sequence aligns with the trajectory's success, though dependencies between components (e.g., runtime as a foundational prerequisite) are inferred but not explicitly stated in the rules.  
2. **Independent Reordering:** The common instructions allow reordering independent installations, but this example does not test such alternatives. The observed sequence is valid, but other orders (e.g., installing `export` earlier) remain untested and could be viable if dependencies are satisfied.  
3. **Prerequisite Enforcement:** Installing a component with missing prerequisites (e.g., attempting `export` before `pdf`) would void the image, as per the rules. The trajectory avoids this by installing required components sequentially.  

**Unresolved Cases:**  
- **Alternative Sequences:** The evidence does not rule out other valid installation orders (e.g., installing `layout` before `font`). The observed sequence is one of many possible paths to `export_ready`.  
- **Prerequisite Scope:** While `runtime` is installed first, it is unclear if it is a strict prerequisite for all subsequent components or merely one of many dependencies.  

**Observations:**  
- The trajectory successfully achieves `export_ready` by installing components in a specific order, with each step adding a new output to `available_outputs`.  
- No irreversible failures occurred, and submission was accepted, confirming the sequence's validity in this case.  

**Caveats:**  
- A single successful example does not confirm that this sequence is the only valid path.  
- The rules do not explicitly define dependencies between components, leaving room for alternative interpretations.
</trajectory_skill>

<trajectory_skill id="CU09-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules:**  
- Installing the `export_ready` component requires prerequisite components not explicitly listed in the trajectory (e.g., `layout_ready`, `text_ready`, or others).  
- The failure in this case (step 4) confirms that missing prerequisites invalidate the installation, as the system voided the candidate due to incomplete dependencies.  

**Applicability:**  
- This rule applies when `install_export` is attempted without confirming all required dependencies (e.g., components like `layout`, `text`, or `raster`).  
- The trajectory demonstrates that even if `font_ready` and `glyph_ready` are installed, `export_ready` cannot be installed without additional prerequisites.  

**Unresolved Cases:**  
- The exact prerequisites for `install_export` are untested (e.g., does it require `layout_ready`, `text_ready`, or other components?).  
- The failure could stem from unobserved dependencies (e.g., a hidden prerequisite or a resource constraint).  

**Alternative Explanations:**  
- The error might relate to resource limits (e.g., work units) rather than missing components, though the trajectory shows sufficient units (11 → 8).  
- The `runtime_ready` starting stock might interact with `export_ready` in ways not yet observed.  

**Observations:**  
- The trajectory rules out installing `export_ready` without prerequisites (e.g., `layout_ready` or `text_ready`).  
- It confirms that missing prerequisites trigger a permanent void, ending the work order.  

**Note:** This skill is provisional and does not establish universal rules. Further testing is required to identify all dependencies for `install_export`.
</trajectory_skill>

<trajectory_skill id="CU09-R06">


### Provisional Skill: Component Installation Dependency Order  
**Supported Rules:**  
1. **Sequential Prerequisite Fulfillment:** Components must be installed in an order that satisfies their dependencies. For example, `install_print` failed due to a missing prerequisite, indicating it requires components not installed in this trajectory (e.g., possibly `layout_ready` or `text_ready` beyond the installed ones).  
2. **Single-Use Installation:** Installing a component that is already ready or lacks prerequisites voids the image. This was observed when `install_print` failed, leaving the image in an invalid state.  
3. **Resource Management:** Each installation consumes one work unit, and remaining calls decrease accordingly. The trajectory shows 11 work units initially, reducing to 6 after the failed `install_print`.  

**Unresolved Cases:**  
- **Print Dependency Uncertainty:** The failure of `install_print` rules out its installation without specific prerequisites (e.g., `layout_ready` or `text_ready`), but the exact dependency chain remains untested.  
- **Independent Installations:** While the trajectory reordered installations (e.g., `install_font` after `install_glyph`), the rules allow independent operations, but this case does not confirm if such reordering is universally valid.  

**Alternative Explanations:**  
- The failure could stem from a missing prerequisite (e.g., `raster_ready` or `preview_ready` not installed).  
- The `install_print` tool might require a prerequisite not listed in the provided tools (e.g., a custom component).  

**Applicability:** This skill applies to workflows requiring precise dependency ordering, but cannot guarantee success without testing all potential prerequisites for critical components like `install_print`.
</trajectory_skill>

<trajectory_skill id="CU09-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules**:  
1. **Prerequisite Dependency**: Installing `preview_ready` requires prior installation of `runtime_ready`, `font_ready`, `glyph_ready`, `text_ready`, and `screen_ready`. This sequence aligns with the observed trajectory where these components were installed before `preview_ready`.  
2. **Single-Use Installation**: Installing a component that is already available (e.g., re-installing `runtime_ready`) voids the image, so each component must be installed exactly once.  
3. **Work Unit Management**: Each installation consumes one work unit, reducing the remaining budget (from 11 to 5 in the trajectory).  

**Applicability**:  
- Valid for work orders requiring `preview_ready` as the final output.  
- Assumes dependencies are explicitly listed in the trajectory (e.g., `preview_ready` depends on earlier components).  

**Unresolved Cases**:  
- **Alternative Order**: Could `preview_ready` be installed earlier if dependencies were met? The evidence rules out this possibility because the trajectory shows `preview_ready` is only added after all prior components.  
- **Untested Dependencies**: The trajectory does not confirm whether `preview_ready` depends on all listed components (e.g., `layout_ready` or `pdf_ready` are absent).  

**Caveats**:  
- This sequence is provisional; other valid orders might exist if dependencies are not strictly linear.  
- The success of this trajectory does not guarantee it is the only valid path, but it is a confirmed working example.  

**Observations**:  
- The trajectory demonstrates that installing `runtime`, `glyph`, `font`, `text`, `screen`, and `preview` in sequence, followed by submission, achieves the goal.  
- No irreversible failures occurred, and the submission was accepted.  

**Conclusion**:  
The observed sequence is a valid skill for achieving `preview_ready`, but alternative dependency structures remain possible.
</trajectory_skill>

<trajectory_skill id="CU09-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `preview_ready` requires specific prerequisites not explicitly listed in the starting stock or earlier steps.  
- **Void Condition**: Attempting to install `preview_ready` without meeting its dependencies voids the candidate image, as observed in the trajectory.  
- **Component Scope**: Only the `preview_ready` output is explicitly required for the task, but its installation depends on unobserved components (e.g., `layout_ready`, `export_ready`, or others).  

**Observations**:  
- The trajectory failed at step 4 when installing `preview_ready`, citing a `missing_processing_prerequisite`.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready`, but these do not satisfy `preview_ready`'s dependencies.  
- The starting stock only included `runtime_ready`, and no other components were installed before the failed attempt.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisites for `preview_ready` (e.g., `layout_ready`, `export_ready`, or `raster_ready`) are not confirmed.  
- **Rule Limitation**: The failure does not definitively prove which components are missing, as the system does not disclose error-specific details.  

**Applicability**:  
This skill applies to tasks requiring `preview_ready` where dependencies are not explicitly stated. It emphasizes verifying prerequisites before installation and avoiding premature attempts.  

**Note**: A single failure does not establish an "always" rule; further testing would confirm required dependencies.
</trajectory_skill>