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

<trajectory_skill id="CU10-R02">


### Provisional Skill: Export Prerequisite Dependency

**Observed Conditions**  
- Installing `export_ready` failed with a "missing_processing_prerequisite" error after installing `font_ready` and `glyph_ready`, despite `runtime_ready` being present in the starting stock.  
- The trajectory confirms that `export_ready` cannot be installed without fulfilling an unspecified prerequisite, which was not met in this case.  

**Established Rules**  
- **Dependency Requirement**: `export_ready` depends on at least one additional unmet prerequisite beyond `runtime_ready`. This could involve another component (e.g., `layout_ready`, `pdf_ready`) or a specific installation order.  
- **Irreversible Failure**: Attempting to install a component with missing prerequisites permanently voids the image and ends the order.  

**Untested Possibilities**  
- The missing prerequisite might be a component not installed in this trajectory (e.g., `layout_ready`, `raster_ready`).  
- The prerequisite could involve a specific sequence of installations (e.g., `export_ready` requiring `font_ready` to be installed *after* `layout_ready`).  

**Alternative Explanations**  
- The failure might stem from a non-component dependency (e.g., insufficient work units, resource constraints).  
- The prerequisite could be a combination of components or a conditional rule not explicitly listed in the tool descriptions.  

**Preserved Scope**  
- Avoid assuming `export_ready` requires any specific component (e.g., `layout_ready`) without further evidence.  
- Reuse `runtime_ready` and inspect available outputs before attempting `export_ready` again.
</trajectory_skill>

<trajectory_skill id="CU10-R08">


### Provisional Skill: **Submit Immediately Upon Required Output Completion**

**Supported Rules & Observations:**  
- The required output `layout_ready` was achieved in **step 4** (after installing `install_layout`). At this point, all prerequisites for the task ("Deliver the workstation with Layout ready") were satisfied.  
- The trajectory continued with unnecessary installations (`install_screen`, `install_export`), which consumed work units and introduced a **missing_processing_prerequisite** error when installing `export`. This suggests that installing components beyond the required output risks violating dependencies or exhausting resources.  

**Applicability:**  
- Submit via `submit_installation` **as soon as** `layout_ready` is confirmed (step 4). Further installations are unnecessary and hazardous.  

**Unresolved Cases:**  
- The dependency graph for `export` is unclear. The error "missing_processing_prerequisite" may stem from unmet dependencies (e.g., missing `runtime_ready` or other components), but this was not explicitly documented in the trajectory.  
- Alternative explanations: The task might have required additional components (e.g., `export`), but the initial instructions explicitly stated the goal was only `layout_ready`.  

**Preserved Alternatives:**  
- If `layout_ready` alone suffices, submission at step 4 is optimal. If additional outputs were required, the trajectory’s failure highlights the need to validate dependencies before installing non-critical components.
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