<trajectory_skill id="CU10-R06">


### Provisional Skill: Glyph Installation Dependency  
**Supported Rules:**  
1. **Glyph Installation Feasibility**: Installing `glyph_ready` is possible if `runtime_ready` is already present (as confirmed by the initial `starting_stock`). This aligns with the successful step 1 in the trajectory.  
2. **Prerequisite Sensitivity**: Subsequent installations (e.g., `preview_ready`) may depend on unobserved prerequisites. The failure in step 5 (`preview_ready` voided) suggests missing dependencies, but the exact requirement remains unresolved.  

**Observations:**  
- The trajectory confirms `glyph_ready` can be installed independently when `runtime_ready` exists.  
- The failure of `install_preview` (step 5) rules out the possibility of installing `preview_ready` without additional components (e.g., `layout_ready` or others not explicitly listed).  
- The example does not establish a universal rule about `preview_ready` dependencies but highlights the risk of missing prerequisites in later steps.  

**Unresolved Cases:**  
- The exact prerequisites for `preview_ready` are not determined.  
- Whether other components (e.g., `font_ready`, `text_ready`) interact with `preview_ready` remains untested.  

**Applicability:**  
This skill applies to work orders requiring `glyph_ready` with `runtime_ready` pre-installed. It advises verifying prerequisites for subsequent components (like `preview_ready`) to avoid irreversible failures.  

**Caveats:**  
A single failure (step 5) does not confirm all dependencies for `preview_ready`, but it invalidates the assumption that `preview_ready` can be installed after `text_ready` alone. Alternative explanations (e.g., resource limits) are preserved.
</trajectory_skill>

<trajectory_skill id="CU10-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness

**Supported Rules:**  
1. **Dependency Order:** Install components in an order that progressively builds toward the required output (`preview_ready`). The trajectory shows `runtime`, `glyph`, `font`, `layout`, `screen`, and finally `preview` being installed sequentially. This suggests a dependency chain where earlier components (e.g., `runtime`, `font`) may be prerequisites for later ones (e.g., `preview`).  
2. **Prerequisite Validation:** Only install components that are not already present in `available_outputs`. The trajectory avoids redundant installations (e.g., no reinstallation of `runtime` after it was added).  
3. **Submission Condition:** Submit the installation **only** when `preview_ready` is in `available_outputs` and all prior steps have succeeded. The final step (`submit_installation`) aligns with this rule.  

**Observations Establish:**  
- The sequence of installations (`runtime → glyph → font → layout → screen → preview`) was valid and led to task success.  
- Each installation step reduced `work_units` by 1 and increased `available_outputs`, confirming no prerequisites were missing.  
- The `starting_stock` had no pre-installed components, so all installations were necessary.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `preview` before `font`) might still work if dependencies are not strictly linear. However, this case does not test such scenarios.  
- Some components (e.g., `layout`, `screen`) may not be strictly required for `preview_ready`, but their inclusion here aligns with the observed success.  

**Evidence Rules Out:**  
- Installing a component already in `available_outputs` (e.g., re-installing `runtime`) would void the image. The trajectory avoids this.  
- Submitting before `preview_ready` is achieved would fail. The trajectory submits only after `preview_ready` is present.  

**Alternative Explanations:**  
- The dependency chain might be coincidental (e.g., `preview` could have been installed first if prerequisites were met).  
- Some components (e.g., `screen`) might be optional but included to meet broader system requirements.  

This skill applies to workflows requiring sequential component installation with a clear end goal, but dependencies and order may vary in other contexts.
</trajectory_skill>

<trajectory_skill id="CU10-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Preview Installation Dependency**: The `install_preview` tool requires specific prerequisites (e.g., `layout_ready`, `raster_ready`, or other components) to succeed.  
- **Prerequisite Check**: Before attempting `install_preview`, verify that all required components (not explicitly listed in the trajectory) are installed.  
- **Single-Use Constraint**: Installing a component that is already present or missing prerequisites voids the image, ending the order.  

**Observations**:  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` (candidate voided).  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (from starting stock), but no evidence of `layout_ready` or `raster_ready`.  
- The failure rules out the possibility that `install_preview` could succeed without these missing components.  

**Unresolved Cases**:  
- The exact prerequisites for `install_preview` are not explicitly stated in the tools or trajectory.  
- Alternative explanations (e.g., `layout_ready` or `raster_ready` being required) remain untested but are inferred from the failure.  

**Applicability**:  
This skill applies to workflows requiring `preview_ready` as a target output. It emphasizes verifying dependencies before installation, avoiding premature steps that could void the image.
</trajectory_skill>

<trajectory_skill id="CU10-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness  
**Supported Rules:**  
- **Dependency Order:** To achieve `print_ready`, install `runtime`, `glyph`, `font`, `text`, `raster`, and `print` in sequence. Each step adds a component to `available_outputs`, ensuring prerequisites are met for subsequent installations.  
- **Submission Condition:** Once `print_ready` is in `available_outputs`, call `submit_installation` to finalize the work order.  

**Observations:**  
- The trajectory demonstrates that installing components sequentially (as listed) satisfies the required output `print_ready` without voiding the image.  
- Each installation step reduced `work_units` and added a new output to `available_outputs`, confirming no missing prerequisites.  

**Unresolved Cases:**  
- **Alternative Orders:** While the observed sequence works, the evidence does not rule out other valid installation orders (e.g., installing `layout` or `export` first, as long as dependencies for `print` are met).  
- **Dependency Scope:** The necessity of installing `runtime`, `glyph`, `font`, `text`, and `raster` before `print` is inferred from the trajectory but not explicitly defined in the rules.  

**Tested Possibility:**  
- Installing `print` without prior components (e.g., omitting `runtime`) would void the image, as seen in the rules.  

**Untested Possibility:**  
- Reordering components like `install_layout` or `install_preview` before `print` might still satisfy requirements if they are not prerequisites for `print`.  

**Conclusion:**  
The observed sequence validates a valid path to `print_ready`, but dependencies and alternative orders remain open for further testing.
</trajectory_skill>

<trajectory_skill id="CU10-R14">


### Skill: Print Component Prerequisite Dependency  
**Supported Rules:**  
- **Print Installation Requires Preview Component:** The trajectory demonstrates that installing the `print_ready` component failed due to a "missing_processing_prerequisite," which the evidence points to the absence of the `preview_ready` component. The available outputs after step 4 included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready`, but not `preview_ready`. This implies that `preview_ready` is a prerequisite for `print_ready`.  
- **Independent Installations May Be Reordered:** The trajectory installs `glyph`, `font`, `layout`, and `text` before `print`, but the failure suggests that `preview` must be installed prior to `print`, even if not explicitly listed in the required output.  

**Observations:**  
- The `install_print` step failed with a "missing_processing_prerequisite" error, confirming that `preview_ready` is a required dependency for `print_ready`.  
- The `preview_ready` component was not installed in the trajectory, despite being a prerequisite.  

**Unresolved Cases:**  
- **Alternative Prerequisites:** While the evidence rules out other missing components (all listed components except `preview` were installed), it does not definitively confirm that `preview` is the sole prerequisite. Other dependencies (e.g., `layout` or `text`) could theoretically be required, but the error explicitly ties the failure to a missing prerequisite, aligning with `preview`.  
- **Order of Installation:** The trajectory installs components in a specific order, but the failure suggests that `preview` must be installed before `print`, even if not explicitly required by the task.  

**Conclusion:**  
The trajectory establishes that `preview_ready` is a prerequisite for `print_ready`, but the evidence does not rule out the possibility of additional dependencies. Future tasks should prioritize installing `preview` before `print` to avoid similar failures.
</trajectory_skill>