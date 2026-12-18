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