<trajectory_skill id="CU06-R01">


### Provisional Skill: Sequential Installation for Export Readiness  
**Supported Rules**:  
- **Component Dependency Chain**: Install `export_ready` only after installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` in sequence.  
- **Single-Use Constraint**: Installing a component that is already present voids the image and ends the order.  
- **Submission Trigger**: Submit only when all required outputs (including `export_ready`) are explicitly listed in `available_outputs`.  

**Observations**:  
- The trajectory shows `export_ready` is installed **last** after six prior components, implying a dependency chain not explicitly defined in the rules.  
- All prior installations (runtime, glyph, font, text, layout, pdf) were necessary to avoid voiding the image during `install_export`.  
- The final submission succeeds only after all components are installed, confirming that `export_ready` requires prior components to be present.  

**Untested Possibilities**:  
- Could `export_ready` depend on fewer components (e.g., only `runtime_ready` and `pdf_ready`)? The evidence does not rule this out, as the trajectory’s order may reflect a specific path rather than a strict dependency.  
- Might independent installations (e.g., `install_preview`) be reordered without affecting `export_ready`? The rules allow reordering, but this trajectory’s success depends on the observed sequence.  

**Unresolved Cases**:  
- The exact dependency relationships between components are not specified in the rules, making this a provisional pattern derived from the example.  
- The necessity of installing non-`export` components (e.g., `font_ready`) remains unexplained by the given context.  

This skill applies to the observed case but cannot be generalized as an "always" rule. Alternative explanations (e.g., resource allocation or hidden prerequisites) remain valid.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


### Provisional Skill: Export Installation Prerequisites  
**Supported Rules**:  
- Install `export_ready` only after confirming all required dependencies (e.g., `font_ready`, `glyph_ready`, or other components) are present.  
- The failure in this case rules out the possibility that `font_ready`, `glyph_ready`, or `runtime_ready` alone suffice as prerequisites for `export_ready`.  
- Independent installations (e.g., `install_font`, `install_glyph`) may be reordered, but missing prerequisites (e.g., `layout_ready`, `text_ready`, or unobserved components) will void the installation.  

**Unresolved Cases**:  
- The exact missing prerequisite for `export_ready` remains unidentified. Possible candidates include `layout_ready`, `text_ready`, or an unlisted component.  
- The interaction between `runtime_ready` (supplied initially) and other components (e.g., `font_ready`, `glyph_ready`) may influence dependency resolution.  

**Observations**:  
- `install_glyph` and `install_font` succeeded, adding `glyph_ready` and `font_ready` to `available_outputs`.  
- `install_export` failed with `missing_processing_prerequisite`, indicating an unmet dependency despite the presence of `font_ready`, `glyph_ready`, and `runtime_ready`.  

**Alternative Explanations**:  
- A missing component (e.g., `layout_ready` or `pdf_ready`) could be required for `export_ready`.  
- A dependency chain (e.g., `font_ready` → `layout_ready` → `export_ready`) may exist but was not fulfilled.  
- The failure could stem from an unobserved prerequisite not listed in the available outputs.  

**Action Guidance**:  
- Prioritize inspecting `available_outputs` before installing `export_ready` to verify all potential dependencies.  
- Avoid installing `export_ready` unless all suspected prerequisites are confirmed.
</trajectory_skill>

<trajectory_skill id="CU06-R08">


### Provisional Skill: **Preview Installation Prerequisites**

**Supported Rules:**  
- Installing the `preview_ready` component requires an unobserved prerequisite not fulfilled in this instance.  
- The failure to install `preview_ready` (step 6) confirms that missing prerequisites void the image, as the candidate was irreversibly failed.  
- Independent installations (e.g., `layout_ready`, `raster_ready`) do not inherently satisfy dependencies for `preview_ready`.  

**Observations:**  
- The trajectory installs `layout_ready` (step 4) and `raster_ready` (step 5) without triggering failures, but `preview_ready` (step 6) fails due to a prerequisite gap.  
- The starting stock included `runtime_ready`, but no other components listed in the `available_outputs` (e.g., `export_ready`, `print_ready`, `pdf_ready`) were installed before the failure.  

**Unresolved Cases:**  
- The specific prerequisite for `preview_ready` remains unidentified. It could involve a missing component (e.g., `export_ready` or `print_ready`) or an installation order dependency.  
- The failure does not rule out scenarios where `preview_ready` could succeed with additional components or in a different sequence.  

**Caveats:**  
- This instance does not establish a universal rule for `preview_ready` dependencies.  
- The failure could stem from an untested interaction between installed components (e.g., `layout_ready` and `raster_ready`) and `preview_ready`.  

**Actionable Insight:**  
When installing `preview_ready`, verify the presence of all unlisted prerequisites (e.g., `export_ready`, `print_ready`, or a hidden dependency) to avoid irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


### Provisional Skill: Dependency Verification for Preview Installation  
**Supported Rules**:  
- **Prerequisite Check**: Before installing `preview_ready`, ensure all required components (e.g., `layout_ready`, `text_ready`, or others) are installed.  
- **Order Flexibility**: Independent installations may be reordered, but prerequisites must be fulfilled.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image, ending the order.  

**Observations**:  
- The trajectory failed at `install_preview` due to a `missing_processing_prerequisite` error, indicating a prerequisite was unmet.  
- Available outputs after installing `text_ready` included `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`, but no explicit mention of `layout_ready` or other dependencies.  
- The starting stock included `runtime_ready`, but this alone was insufficient for `preview_ready`.  

**Unresolved Cases**:  
- The exact prerequisite for `preview_ready` is unspecified (e.g., could be `layout_ready`, `export_ready`, or another component).  
- The failure could stem from an untested dependency (e.g., `layout_ready`) or an implicit requirement not listed in the tools.  

**Alternative Explanations**:  
1. **Missing Prerequisite**: `preview_ready` requires a component not installed (e.g., `layout_ready`).  
2. **Order Dependency**: Even with `text_ready`, `preview_ready` might depend on a specific sequence (e.g., `layout` before `preview`).  
3. **Tool Limitation**: The `install_preview` tool may have an unlisted prerequisite (e.g., `raster_ready` or `pdf_ready`).  

**Actionable Insight**:  
Verify all dependencies for `preview_ready` via `inspect` before installation. This avoids voiding the image and ensures efficient use of work units.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


### Provisional Skill: Print Installation Dependency Chain  
**Supported Rules:**  
- **Installation Order Flexibility:** Independent components (e.g., `runtime`, `font`, `text`, `layout`, `raster`) can be installed in any order, as per the "independent legal installations may be reordered" rule.  
- **Critical Final Step:** The `print_ready` output is achieved only after installing the `print` component, which is explicitly required by the task.  
- **Resource Management:** Each installation consumes one work unit, and the trajectory demonstrates that sufficient units (11 → 4) were available to complete the sequence.  

**Observations Establish:**  
- The `print_ready` output was successfully generated after installing the `print` component (Step 7), confirming its validity as a terminal step.  
- The trajectory’s success (accepted outcome) validates that the sequence of installations (runtime → glyph → font → text → layout → raster → print) meets the task’s requirements.  

**Untested Possibility:**  
- The order of installing non-`print` components (e.g., `runtime`, `font`, `text`) may not be strictly required. The evidence does not rule out alternative sequences (e.g., installing `print` first if prerequisites are met).  

**Evidence Rules Out:**  
- Installing `print` without prior components (e.g., skipping `layout` or `raster`) would violate the "single-use" rule, as missing prerequisites void the image. This case confirms that `print` was installed after necessary dependencies.  

**Alternative Explanations:**  
- The `print_ready` output might depend on implicit prerequisites (e.g., `layout` or `raster`), but the task’s rules do not explicitly define such dependencies. The trajectory’s success does not confirm or deny these.  
- The `submit_installation` step was valid because all required outputs (including `print_ready`) were present, aligning with the "submit when every requested output is ready" rule.  

This skill applies to workflows requiring `print_ready` as the final output, but dependencies for intermediate components remain open to reordering.
</trajectory_skill>