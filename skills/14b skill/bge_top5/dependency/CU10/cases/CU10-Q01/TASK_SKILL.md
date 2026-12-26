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

<trajectory_skill id="CU10-R11">


### Provisional Skill: Preview Installation Dependency Chain

**Observed Rule**:  
To achieve `preview_ready`, the sequence **Runtime → Glyph → Font → Layout → Screen → Preview** must be installed in order. Each prior component's output (`runtime_ready`, `glyph_ready`, etc.) is a prerequisite for the next installation. This order was validated in the trajectory where all steps succeeded without voiding the image.

**Applicability**:  
- **Required Output**: `preview_ready` necessitates installing all preceding components in the observed sequence.  
- **Resource Constraints**: Installation attempts consume work units (1 per step). The trajectory used 6 steps (Runtime, Glyph, Font, Layout, Screen, Preview) and 1 submission, costing 6 work units (leaving 5 unused).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not confirm whether reordering components (e.g., installing `font_ready` before `glyph_ready`) would succeed. The rules allow independent installations to be reordered, but this case only tested one sequence.  
- **Missing Prerequisites**: Installing `preview_ready` directly without prior components would void the image, but this was not explicitly tested here.  

**Preserved Alternatives**:  
- Other dependency chains (e.g., installing `layout_ready` before `font_ready`) might work if they satisfy hidden prerequisites.  
- The trajectory did not test whether partial installations (e.g., skipping `screen_ready`) could still achieve `preview_ready`.  

**Conclusion**:  
This trajectory establishes a functional dependency chain for `preview_ready` but does not prove it is the only valid sequence. Future tasks should test alternative orders to confirm or refute this provisional rule.
</trajectory_skill>

<trajectory_skill id="CU10-R12">


### Provisional Skill: Preview Installation Dependency

**Supported Rule:**  
To install the `preview_ready` component, the `layout_ready` prerequisite must be installed first. The trajectory shows that installing `preview` without `layout_ready` caused a `missing_processing_prerequisite` failure, voiding the image.

**Applicability:**  
- **Established:** The evidence rules out installing `preview` without `layout_ready`.  
- **Untested:** Whether other components (e.g., `raster_ready`, `export_ready`) are also prerequisites for `preview` remains unverified.  

**Unresolved Cases:**  
- The dependency graph for `preview` is not fully specified. While `layout_ready` is confirmed as a prerequisite, the system may require additional components not tested in this instance.  

**Preserved Inputs/Operations:**  
- Reuse `runtime_ready` from `starting_stock`.  
- Install `layout_ready` before attempting `preview`.  
- Avoid redundant installations (e.g., `font`, `glyph`, `text` were installed but unrelated to the failure).  

**Goal Scope:**  
Focus on installing only the minimal required components (`layout`, `preview`) to achieve `preview_ready` without voiding the image.
</trajectory_skill>