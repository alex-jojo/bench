<trajectory_skill id="CU10-R01">


### Provisional Skill: Export Component Installation Sequence

**Supported Rules:**
- To achieve `export_ready`, the trajectory shows a sequence requiring:  
  `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_raster` → `install_pdf` → `install_export`.  
- Each installation step incrementally builds prerequisites for the final `export_ready` output.  
- Submission (`submit_installation`) is valid only after all required components are installed and `export_ready` is confirmed.  

**Applicability:**  
- This sequence applies when the initial state has no pre-installed components (`starting_stock` empty).  
- The order suggests dependencies: `runtime_ready` is foundational, followed by `glyph`, `font`, `text`, `raster`, `pdf`, and finally `export`.  

**Unresolved Cases:**  
- The evidence does **not** rule out alternative installation orders (e.g., reordering `install_raster` and `install_pdf`).  
- It is **untested** whether subsets of these components could suffice for `export_ready` in other contexts.  
- No information is provided about dependencies between components (e.g., whether `pdf_ready` is strictly required for `export_ready`).  

**Observations from the Trajectory:**  
- All intermediate installations (`runtime_ready`, `glyph_ready`, etc.) were confirmed via `available_outputs` before proceeding.  
- The final submission succeeded only after `export_ready` was explicitly listed in `available_outputs`.  
- No irreversible failures occurred, indicating the sequence was valid for this specific work order.  

**Preserved Alternatives:**  
- Other components (e.g., `preview_ready`, `print_ready`) were not involved here but might be required for different `required_output` goals.  
- The role of `work_units` and `remaining_calls` in prioritizing steps remains unexplored in this case.
</trajectory_skill>

<trajectory_skill id="CU10-R09">


### Provisional Skill: PDF Component Installation Sequence

**Supported Rule:**  
To achieve `pdf_ready`, install components in the following order:  
1. **Runtime** (foundational prerequisite)  
2. **Glyph**, **Font**, **Text**, **Raster** (interdependent mid-tier components)  
3. **PDF** (final target component)  

**Applicability:**  
- This sequence succeeded in the observed trajectory (`CU10-R09`) with no irreversible failures.  
- The order suggests dependencies: `runtime_ready` must be installed first, followed by glyph/font/text/raster (which may have interdependencies not explicitly tested here), and finally `pdf_ready`.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative orders (e.g., installing `font` before `runtime`) or skipping non-critical components (e.g., `glyph`) might still work but were not tested in this case.  
- **Evidence-Ruled-Out Cases:** Installing `pdf` without prior installation of `runtime` (or other mid-tier components) would fail, as the trajectory voided the image only when prerequisites were missing.  

**Preserved Alternatives:**  
- The trajectory does not confirm whether `glyph`, `font`, `text`, or `raster` are strictly required for `pdf_ready` (e.g., `raster` might be optional in other scenarios).  
- Independent installations (e.g., `install_screen` or `install_export`) were not tested here and could be reordered without conflict.  

**Observations from Trajectory:**  
- All steps used `install_*` tools directly, without prior inspection, suggesting the sequence was pre-determined.  
- Submission succeeded only after all required outputs (`pdf_ready`) were explicitly produced.  

**Note:** This rule applies to this instance but cannot be generalized as an "always" rule without further testing.
</trajectory_skill>

<trajectory_skill id="CU10-R10">


### Provisional Skill: PDF Installation Prerequisites

**Observed Rule:**  
The `install_pdf` tool requires the `layout_ready` output to be present before execution. This is inferred from the failure of step 4, where `install_pdf` triggered a `missing_processing_prerequisite` error despite `font_ready`, `glyph_ready`, and `runtime_ready` being available. The absence of `layout_ready` in the `available_outputs` list at step 4 confirms this dependency.

**Applicability:**  
In this instance, the PDF component depends on the Layout component being installed first. The trajectory shows that installing `font` and `glyph` alone was insufficient to satisfy PDF's prerequisites.

**Unresolved Cases:**  
- Whether other components (e.g., `raster_ready`, `screen_ready`) might also be prerequisites for PDF.  
- Whether `layout_ready` is a universal prerequisite for PDF across all work orders or context-specific to this case.  

**Alternative Explanations Preserved:**  
The evidence does not rule out the possibility that additional prerequisites (e.g., `text_ready` or `preview_ready`) might also be required, or that the failure was due to an unrelated resource constraint (e.g., work units). However, the absence of `layout_ready` is the only directly observed missing condition.  

**Actionable Insight:**  
To install PDF successfully, ensure `layout_ready` is present in `available_outputs` before invoking `install_pdf`. Reuse existing outputs (e.g., `runtime_ready`) and prioritize installing missing dependencies in the order implied by the error feedback.
</trajectory_skill>

<trajectory_skill id="CU10-R13">


### Provisional Skill: Print Installation Dependency Sequence

**Supported Rule:**  
To achieve `print_ready`, install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` in sequence before installing `print_ready`. This order was observed in the successful trajectory where each prerequisite component was installed prior to `print_ready`, ensuring no irreversible failure.

**Applicability:**  
- **Observed Steps:** The trajectory installed `runtime`, `glyph`, `font`, `text`, `raster`, and finally `print`, with each step adding to `available_outputs` without voiding the image.  
- **Resource Constraints:** The order reused outputs incrementally, preserving work units and calls, aligning with the instruction to minimize calls.  

**Unresolved Cases:**  
- **Untested Possibilities:** Alternative dependency orders (e.g., installing `raster` after `print`) are untested and could fail if prerequisites are missing.  
- **Evidence-Ruled-Out Cases:** Installing `print` without prior installation of `runtime`, `glyph`, `font`, `text`, or `raster` would void the image (as per the irreversible failure rule).  

**Preserved Alternatives:**  
Other dependency chains (e.g., `runtime` → `layout` → `print`) might exist but were not validated in this case. The example does not confirm or rule out non-linear installation paths.  

**Key Constraint:**  
Installation is single-use; attempting to reinstall a component already in `available_outputs` would void the image.
</trajectory_skill>

<trajectory_skill id="CU10-R14">


### Provisional Skill: Print Installation Prerequisite Dependency

**Observed Conditions**:  
- The trajectory attempted to install `print_ready` after installing `glyph`, `font`, `layout`, and `text`, but the installation failed with a "missing_processing_prerequisite" error.  
- The initial state included `runtime_ready`, and all intermediate installations (glyph, font, layout, text) completed successfully without voiding the image.  

**Established Rule**:  
- Installing `print_ready` requires prerequisites beyond the installed components (`glyph`, `font`, `layout`, `text`, `runtime`). The failure indicates a missing dependency critical for `print_ready` activation.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: The specific missing prerequisite (e.g., `raster`, `export`, or another component) is unknown. The trajectory does not confirm whether installing additional components (e.g., `raster_ready`) would resolve the dependency.  
- **Ruled Out**: The failure was not caused by redundant installations, resource exhaustion, or invalid action formatting. The error explicitly points to a missing prerequisite, not a system constraint or order violation.  

**Alternative Explanations Preserved**:  
- The missing prerequisite could be a non-installed component (e.g., `raster`, `export`) or an unmet configuration condition. The evidence does not confirm which dependency is unmet.  

**Applicability**:  
- Future tasks requiring `print_ready` must verify all potential prerequisites (e.g., `raster`, `export`, or others) are installed before attempting `install_print`. Independent installations may need reordering to satisfy dependencies.  

**Unresolved Cases**:  
- No evidence confirms whether installing `raster` or `export` would resolve the prerequisite gap. A single trajectory cannot establish an "always" rule for dependencies.
</trajectory_skill>