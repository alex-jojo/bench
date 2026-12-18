<trajectory_skill id="CU11-R06">


### Skill: Component Installation Dependency Management  
**Supported Rules**:  
1. **Prerequisite Validation**: Install components only after confirming all required prerequisites are met (e.g., `print_ready` may depend on `layout_ready` or `text_ready`).  
2. **Order Sensitivity**: Independent installations can be reordered, but dependencies must be resolved before attempting to install a component (e.g., `print_ready` failed due to an unmet prerequisite).  
3. **Resource Availability**: Check `available_outputs` before installation to avoid voiding the image (e.g., `print_ready` was attempted without its required dependency).  

**Applicability**:  
- Validates when components like `print_ready` fail due to missing prerequisites (e.g., `layout_ready` or `text_ready` not being installed).  
- Rules out installing `print_ready` without confirming its dependencies (e.g., `layout_ready` was installed, but another component like `raster_ready` or `preview_ready` may have been required).  

**Unresolved Cases**:  
- The exact prerequisite for `print_ready` is unclear (could be a hidden dependency or an unlisted component).  
- The failure does not establish a universal rule for `print_ready` but highlights the necessity of dependency checks.  

**Observations**:  
- `print_ready` installation failed at step 5 with `missing_processing_prerequisite`, despite `layout_ready`, `text_ready`, and other components being available.  
- The task failed to meet the goal of delivering `glyph_ready` due to the failed installation, but `glyph_ready` was already installed in step 1.  

**Preserved Alternatives**:  
- `print_ready` might require a component not listed in `available_outputs` (e.g., `raster_ready` or `screen_ready`).  
- The failure could stem from a missing resource (e.g., work units) or an unmet legal installation order.
</trajectory_skill>

<trajectory_skill id="CU11-R11">


### Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
1. **Dependency Chain:** Install components in the order `Runtime → Glyph → Font → Layout → PDF → Screen → Preview` to ensure all prerequisites for `preview_ready` are met. Each step adds a component that enables subsequent installations or directly contributes to the final output.  
2. **Resource Management:** Each installation consumes one work unit, requiring careful tracking to avoid depletion before submission.  
3. **Submission Timing:** Submit only after all required outputs (including `preview_ready`) are installed and verified.  

**Observations:**  
- The trajectory successfully installs components incrementally, with each step increasing `available_outputs` and reducing work units.  
- The final submission was accepted after `preview_ready` was added, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Orders:** Independent installations (e.g., installing `Preview` earlier) might work if dependencies are satisfied, but this case does not test such scenarios.  
- **Prerequisite Conflicts:** The evidence does not clarify if components like `Runtime` or `Screen` are strictly required for `Preview`, though their installation precedes it.  

**Caveats:**  
- This sequence is validated for the given conditions but does not guarantee success in all scenarios. Other valid orders may exist if dependencies are explicitly met.  
- The starting stock’s emptiness necessitates all installations, whereas scenarios with pre-existing components might differ.
</trajectory_skill>

<trajectory_skill id="CU11-R12">


### Provisional Skill: Preview Installation Dependency  
**Supported Rules**:  
- **Prerequisite Check**: Installing `preview_ready` requires all dependent components to be installed first. Missing prerequisites (e.g., `layout_ready`, `text_ready`, or others) cause irreversible failure.  
- **Resource Management**: Each installation consumes 1 work unit. Installing unnecessary components (e.g., `glyph_ready`, `font_ready`) may deplete resources, risking failure for subsequent steps.  
- **Independent Reordering**: Legal installations (e.g., `text_ready`, `font_ready`) can be reordered, but dependencies must be resolved before `preview_ready`.  

**Observations**:  
- The trajectory failed at `install_preview` due to a **missing processing prerequisite**, confirmed by the `candidate_void` status.  
- Prior steps installed `glyph_ready`, `font_ready`, `text_ready`, and `runtime_ready` (from starting stock), but these may not satisfy `preview_ready`'s dependencies.  
- The failure rules out the possibility of installing `preview_ready` without its prerequisites, even if other components are present.  

**Unresolved Cases**:  
- **Unknown Dependencies**: The exact prerequisites for `preview_ready` are not explicitly stated in the context, leaving alternative explanations (e.g., missing `layout_ready`, `pdf_ready`, or `raster_ready`).  
- **Resource Trade-offs**: Installing non-critical components (e.g., `glyph_ready`) may indirectly affect resource availability for critical steps.  

**Preserved Alternatives**:  
- `preview_ready` might depend on components not installed (e.g., `layout_ready`, `print_ready`).  
- The failure could stem from an unlisted prerequisite (e.g., a legal installation step omitted).  

**Applicability**: This skill applies to workflows requiring `preview_ready`, emphasizing dependency validation before installation.
</trajectory_skill>

<trajectory_skill id="CU11-R14">


### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install only missing components** required for `print_ready` (e.g., `layout_ready`, `text_ready`, or others).  
- **Prerequisites must be met** before installing `print_ready`; missing prerequisites cause irreversible failure.  
- **Independent installations** (e.g., `install_font`, `install_glyph`) can be reordered but must complete before `print_ready`.  

**Observations**:  
- `print_ready` failed due to a **missing processing prerequisite** after installing `layout_ready`, `text_ready`, and others.  
- The available outputs at failure included `font_ready`, `glyph_ready`, `layout_ready`, `runtime_ready`, and `text_ready` but **not** `preview_ready`, `export_ready`, or `raster_ready`.  
- The **voided candidate** indicates a prerequisite not met, but the exact missing component is **unresolved** (could be any uninstalled component).  

**Unresolved Cases**:  
- **Untested possibility**: `print_ready` requires `preview_ready` or `export_ready` (not installed in the trajectory).  
- **Evidence rules out**: `print_ready` can be installed without `font_ready` or `glyph_ready` (since they were installed earlier but not critical to the failure).  

**Action Guidance**:  
- Verify dependencies for `print_ready` (e.g., via `inspect`) before attempting installation.  
- Ensure all prerequisite components (e.g., `layout_ready`, `text_ready`, or others) are installed.  
- Avoid installing `print_ready` until all required components are confirmed.  

**Note**: A single trajectory cannot confirm or deny all dependencies; this skill preserves alternative explanations.
</trajectory_skill>

<trajectory_skill id="CU11-R16">


### Provisional Skill: Sequential Component Installation with Prerequisite Checks  
**Supported Rules:**  
1. **Order Dependency:** Install components in a sequence that satisfies prerequisites. For example, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` were installed incrementally, suggesting dependencies (e.g., `text_ready` may be required for `layout_ready`).  
2. **Prerequisite Validation:** Before installing a component, ensure all its dependencies are present. The failure to install `preview_ready` (due to "missing_processing_prerequisite") indicates an untested possibility: `preview_ready` may require an unstated component (e.g., `screen_ready` or `print_ready`) or a specific order not observed in this case.  
3. **Resource Management:** Track work units and calls. Installing `raster_ready` consumed 5 work units (from 11 to 6), leaving sufficient units for subsequent steps.  

**Observations:**  
- The successful installation of `raster_ready` (step 5) confirms that prior components (`font_ready`, `glyph_ready`, `layout_ready`, `text_ready`, and `runtime_ready`) were valid prerequisites.  
- The failed `preview_ready` installation (step 6) rules out `raster_ready` as the missing prerequisite but leaves unresolved whether `preview_ready` requires an unstated dependency (e.g., `screen_ready` or `print_ready`).  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` remains unidentified. While the trajectory shows `preview_ready` was attempted after `raster_ready`, the failure suggests an unmet dependency not listed in the starting stock or earlier steps.  
- The sequence of installing non-target components (e.g., `font`, `glyph`, `text`, `layout`) may reflect hidden dependencies for the final target (`raster_ready`) or unrelated legal installations.  

**Applicability:**  
This skill applies to work orders requiring multiple component installations with explicit prerequisites. It does not establish a universal rule for all components but highlights the need to validate dependencies before installation.
</trajectory_skill>