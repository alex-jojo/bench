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

<trajectory_skill id="CU06-R11">


### Provisional Skill: Sequential Component Installation for Preview Readiness  
**Supported Rules:**  
- **Dependency Order:** To achieve `preview_ready`, components must be installed in the sequence: `runtime`, `glyph`, `font`, `screen`, then `preview`. This order ensures prerequisites are met before finalizing the target output.  
- **Single-Use Constraint:** Installing a component that is already ready or missing prerequisites voids the image, so steps must align with available_outputs and starting_stock.  
- **Resource Management:** Each installation consumes 1 work unit, requiring careful tracking of remaining calls and units.  

**Observations:**  
- The trajectory successfully installs `runtime`, `glyph`, `font`, `screen`, and `preview` in sequence, with each step adding a new output to `available_outputs`.  
- Submission succeeds only after all required components (including non-target ones like `runtime` and `screen`) are installed, implying hidden dependencies.  

**Unresolved Cases:**  
- **Alternative Paths:** The evidence does not rule out other installation orders (e.g., installing `screen` before `font`) if dependencies are explicitly defined elsewhere.  
- **Generalization:** This sequence works for this instance but may not apply universally; a single example cannot establish an "always" rule.  

**Caveats:**  
- The observed success relies on the specific order of installations, but the rules do not explicitly state why these components are prerequisites. Other trajectories might require different sequences.  
- The `submit_installation` tool is valid only when all requested outputs (including non-target components) are ready, as demonstrated here.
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