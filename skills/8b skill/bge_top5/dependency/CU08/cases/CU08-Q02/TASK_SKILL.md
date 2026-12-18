<trajectory_skill id="CU08-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  

**Supported Rules:**  
1. **Dependency Chain:** To achieve `export_ready`, a sequence of components must be installed in the order: `glyph`, `font`, `text`, `layout`, `raster`, `pdf`, and finally `export`. This order ensures all prerequisites for `export_ready` are met, even if the target output explicitly names only `export_ready`.  
2. **Submission Condition:** Submission requires all outputs (including those not explicitly named in `required_output`) to be ready. The `submit_installation` tool is triggered only when every output listed in `available_outputs` is complete.  

**Observations Establish:**  
- The trajectory demonstrates that installing `export_ready` depends on intermediate components (e.g., `layout`, `pdf`, `raster`) being installed first.  
- Each installation step incrementally adds outputs to `available_outputs`, with `export_ready` being the final component installed before submission.  
- The process score increases linearly with each step, suggesting that each installation contributes to the overall success, even if indirectly.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., installing `pdf` before `layout`) might also work, but this example does not confirm or rule out such sequences.  
- The necessity of all intermediate components for `export_ready` is inferred from the trajectory but not explicitly stated in the rules.  

**Evidence Rules Out:**  
- Installing `export_ready` without prior components (e.g., skipping `layout` or `pdf`) would void the image, as the trajectory shows no such attempt.  
- Submitting before all outputs are ready (e.g., omitting `raster`) would fail, as the final step explicitly waits for all components.  

**Alternative Explanations:**  
- The sequence might reflect a hidden dependency graph (e.g., `export` requiring `pdf` for rendering).  
- The order could be arbitrary, with the trajectory coincidentally aligning with a valid path.  

This skill applies to workflows where `export_ready` is the target, but intermediate components are prerequisites. It does not generalize to cases where dependencies differ.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Provisional Skill: Export Installation Dependency

**Supported Rules:**  
- **Install Export** requires all prerequisites to be fulfilled before attempting installation.  
- **Prerequisites for Export** may include components like `layout_ready`, `pdf_ready`, or others not explicitly listed in the trajectory (e.g., `raster_ready`, `screen_ready`).  
- **Independent Installations** (e.g., `font_ready`, `text_ready`) do not satisfy Export's dependencies.  

**Applicability:**  
This rule applies when the target output is `export_ready`, and the available outputs do not include the required dependencies for Export. The trajectory demonstrates that installing `font` and `text` alone is insufficient.  

**Unresolved Cases:**  
- The exact prerequisites for `export_ready` are not explicitly stated in the evidence.  
- The failure could stem from missing components like `layout_ready` or `pdf_ready`, which are not tested here.  

**Observations:**  
- The installation of `export_ready` failed due to a `missing_processing_prerequisite` after installing `font` and `text`.  
- The system rules out that `font_ready` and `text_ready` alone are sufficient for Export.  

**Alternative Explanations:**  
- The Export component might depend on a hidden or unlisted prerequisite (e.g., `runtime_ready` was already present, but `layout_ready` was missing).  
- The failure could also result from a missing resource (e.g., work units) during the final installation step.  

**Action Guidance:**  
Before installing `export_ready`, verify the presence of all required dependencies (e.g., `layout_ready`, `pdf_ready`) and ensure sufficient work units are available. Use `inspect` to confirm available outputs and prerequisites.
</trajectory_skill>

<trajectory_skill id="CU08-R08">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
- **Installation Order:** To achieve `layout_ready`, the components `glyph_ready`, `font_ready`, and `text_ready` must be installed first. This is evidenced by the trajectory's successful progression from `glyph` → `font` → `text` → `layout` installations, each producing a prerequisite for the next.  
- **Independent Operations:** Components like `screen_ready` and `export_ready` are optional and unrelated to the target `layout_ready`, as their installation (steps 5 and 6) occurred after the task’s required output was already fulfilled.  

**Unresolved Cases:**  
- **Export Failure:** The `install_export` step failed due to a `missing_processing_prerequisite`, but the specific missing component or dependency is not identified in the trajectory. This could stem from unobserved prerequisites (e.g., `raster_ready` or `preview_ready`) or an unrelated system constraint.  
- **Task Scope:** The trajectory included unnecessary installations (e.g., `screen`, `export`) beyond the required `layout_ready`, suggesting potential ambiguity in the task’s definition of "required_output."  

**Observations:**  
- The sequence `glyph → font → text → layout` was critical for success, as their installation enabled `layout_ready` without voiding the image.  
- The failure of `install_export` does not invalidate the earlier steps, as the task’s success hinges on `layout_ready`, not `export_ready`.  

**Alternative Explanations:**  
- The `export` failure might be due to a missing prerequisite (e.g., `pdf_ready` or `print_ready`) not installed in the trajectory.  
- The task’s `required_output` could have been misinterpreted, leading to extra installations that were not strictly necessary.  

This skill applies to workflows requiring sequential component installation, but it does not establish an absolute rule for all cases.
</trajectory_skill>

<trajectory_skill id="CU08-R16">


### Provisional Skill: Targeted Component Installation for Required Output

**Supported Rules:**  
1. **Install Only Required Components:** Focus exclusively on installing components necessary for the `required_output` (e.g., `raster_ready`). Avoid installing unrelated components (e.g., `pdf_ready`) that are not explicitly needed for the task.  
2. **Dependency Order Matters:** Install components in an order that ensures prerequisites for the target output are met before attempting to install it. For example, if `raster_ready` depends on `layout_ready` or `text_ready`, these should be installed first.  
3. **Avoid Unnecessary Actions:** Installing non-essential components (e.g., `pdf_ready`, `screen_ready`) may introduce dependencies or void the image if prerequisites are unmet, leading to task failure.  

**Observations:**  
- The trajectory failed due to an irreversible failure during `install_pdf`, which was not required for the target `raster_ready`. This rules out the possibility that `pdf_ready` is a prerequisite for `raster_ready` in this context.  
- The available outputs after steps 1–5 included `font_ready`, `glyph_ready`, `layout_ready`, `screen_ready`, and `text_ready`, but `raster_ready` was never installed. This confirms the task failure was due to omitting the required component.  

**Unresolved Cases:**  
- **Alternative Dependency Paths:** It is possible that `raster_ready` depends on components not installed (e.g., `print_ready`, `preview_ready`), but the evidence does not confirm this.  
- **Prerequisite Conflicts:** The failure during `install_pdf` suggests that installing unrelated components may trigger hidden prerequisites, but this is untestable without further data.  

**Applicability:**  
This skill applies to work orders where the target output is explicitly defined (e.g., `raster_ready`). It assumes that only components directly contributing to the required output should be installed, and that unnecessary installations risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU08-R19">


### Provisional Skill: Sequential Component Installation for Text Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install `runtime_ready`, `glyph_ready`, `font_ready` before `text_ready` to satisfy prerequisites for the required output (`text_ready`).  
2. **Single-Use Installation**: Each component must be installed exactly once; reinstallation or installation of already-ready components voids the image.  
3. **Resource Management**: Use remaining work units efficiently (e.g., 11 units initially, 7 left after submission).  

**Applicability**:  
- Valid for work orders requiring `text_ready` where dependencies (e.g., `runtime`, `font`, `glyph`) are missing and no explicit dependency rules are defined.  
- Assumes components are installed in the observed sequence to avoid voiding the image.  

**Unresolved Cases**:  
- **Alternative Orders**: Other installation sequences (e.g., `font` before `glyph`) may also work if dependencies are satisfied, but this is untested.  
- **Implicit Dependencies**: The trajectory assumes `text_ready` depends on `font`, `glyph`, and `runtime`, but this is inferred from the success of the observed sequence, not explicitly stated in the context.  

**Evidence Rules Out**:  
- Installing `text_ready` without prior `font`, `glyph`, or `runtime` would void the image (as seen in the trajectory's irreversible failure prevention).  
- Submitting before all required outputs are ready (e.g., missing `text_ready`) would fail, as the trajectory successfully submitted only after `text_ready` was installed.  

**Preserved Alternatives**:  
- The observed sequence is one valid path, but other dependency-respecting orders (e.g., `font` → `glyph` → `runtime`) may also work if prerequisites are met.  
- The role of `runtime` as a foundational component is implied but not explicitly confirmed by the data.
</trajectory_skill>