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

<trajectory_skill id="CU06-R14">


### Skill: Print Installation Prerequisite Dependency  
**Supported Rules**:  
- **Install Print requires Layout** (or another prerequisite not explicitly listed in the trajectory).  
- **Missing prerequisites void the installation** (confirmed by the failed attempt).  
- **Independent installations may be reordered** (e.g., Layout could be installed before Print).  

**Observations**:  
- The trajectory failed at `install_print` due to a **missing processing prerequisite**, indicating the Print component depends on an uninstalled prerequisite (likely **layout_ready**, as it was not in `available_outputs`).  
- **Font, Glyph, Text, and Screen** were installed successfully, but **Layout** was absent.  
- **Runtime** was present from `starting_stock`, but it is not explicitly tied to Print.  

**Unresolved Cases**:  
- The exact prerequisite for Print is **untested** (could be Layout, PDF, Export, or another component).  
- The failure could also stem from **work unit exhaustion** (6 units remaining after the failed step), though the error explicitly cited a prerequisite issue.  

**Alternative Explanations**:  
- The Print component might depend on **PDF** or **Raster** (not installed).  
- The failure could be due to an **unlisted dependency** (e.g., a hidden system requirement).  

**Applicability**:  
- This rule applies when **Print is the target output** and **Layout (or another prerequisite) is missing**.  
- It does **not** establish a universal rule (e.g., Print may require different prerequisites in other contexts).  

**Action Guidance**:  
- Always inspect `available_outputs` before installing Print.  
- Prioritize installing **Layout** (or other untested prerequisites) if Print fails.
</trajectory_skill>