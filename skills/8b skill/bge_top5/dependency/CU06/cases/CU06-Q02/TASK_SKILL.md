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

<trajectory_skill id="CU06-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness

**Supported Rules:**  
1. **Dependency Order:** Install components in the sequence: `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`. This order ensures prerequisites are met before installing the final `pdf_ready` output.  
2. **Prerequisite Check:** Only install components that are explicitly required for the final output (`pdf_ready`), avoiding unnecessary steps.  
3. **Resource Management:** Each installation consumes one work unit; monitor remaining units to avoid premature exhaustion.  

**Observations:**  
- The trajectory successfully achieved `pdf_ready` by sequentially installing components, with each step adding a new output to `available_outputs`.  
- The order of installation aligns with the observed steps, suggesting dependencies where later components (e.g., `layout`, `pdf`) rely on earlier ones (e.g., `font`, `text`).  

**Unresolved Cases:**  
- **Alternative Order:** The evidence does not rule out other valid installation sequences if dependencies are met. For example, `runtime` might not strictly precede `glyph` in all scenarios.  
- **Implicit Dependencies:** The exact dependencies between components (e.g., why `layout` must come before `pdf`) are not explicitly stated in the context, leaving room for alternative explanations.  

**Caveats:**  
- A single successful trajectory does not confirm this order is universally optimal. Other sequences might work if dependencies are satisfied.  
- The skill assumes that all required components for `pdf_ready` are included in the installation steps, but missing components could invalidate the process.  

**Applicability:**  
Use this sequence when the target output is `pdf_ready` and the starting stock is empty. Adjust order if dependencies differ in other instances.
</trajectory_skill>

<trajectory_skill id="CU06-R10">


### Provisional Skill: Component Dependency Resolution for PDF Installation  
**Supported Rules**:  
1. **Prerequisite Check**: Install PDF requires all dependencies (e.g., layout, text, or other components) to be installed before attempting the PDF installation.  
2. **Order Sensitivity**: Installation order matters; missing intermediate components (e.g., layout or text) can void the PDF installation.  
3. **Reuse Readiness**: Reuse existing outputs (e.g., `runtime_ready` from starting stock) to avoid redundant steps.  

**Applicability**:  
- Valid for work orders requiring `pdf_ready` where `runtime_ready` is pre-installed.  
- Applicable when `install_pdf` fails due to unmet prerequisites, as observed in the trajectory.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact missing prerequisite for `pdf_ready` (e.g., `layout_ready`, `text_ready`, or `export_ready`) remains undetermined.  
- **Evidence Rules Out**: `runtime_ready` was already present, so it was not the missing component.  

**Observations**:  
- Installing `glyph_ready` and `font_ready` succeeded but did not satisfy `pdf_ready`'s dependencies.  
- The failed `install_pdf` attempt confirmed that prerequisites were unmet, ending the order.  

**Preserved Alternatives**:  
- The trajectory does not confirm whether `layout_ready` or other components were required, leaving room for alternative explanations.  
- Independent installations (e.g., `install_preview` or `install_raster`) might also influence dependency resolution but were not tested here.  

**Action Guidance**:  
Before attempting `install_pdf`, inspect available outputs to confirm all prerequisites (e.g., `layout_ready`, `text_ready`) are installed. Reorder steps if dependencies are missing.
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