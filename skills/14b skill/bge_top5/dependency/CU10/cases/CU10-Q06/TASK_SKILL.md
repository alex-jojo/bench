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