<trajectory_skill id="CU09-R04">


### Provisional Skill: Font Installation Dependency Management

**Supported Rules:**  
- **Font Installation**: Installing `install_font` directly achieves `font_ready` if `runtime_ready` is already present (as in starting_stock). This is confirmed by Step 2, where `font_ready` was successfully produced without prior dependencies beyond `runtime_ready`.  
- **Avoid Unnecessary Installations**: Installing components unrelated to the required output (e.g., `install_pdf` in Step 4) risks voiding the image due to unmet prerequisites. The failure in Step 4 indicates that `pdf_ready` required uninstalled dependencies (e.g., `layout_ready` or `export_ready`), which were not validated.  

**Applicability:**  
- When `runtime_ready` is preloaded, `install_font` is sufficient for `font_ready`.  
- Avoid chaining unrelated installations (e.g., `install_glyph`, `install_text`) unless explicitly required by the target output.  

**Unresolved Cases:**  
- The trajectory does not confirm whether `install_glyph` or `install_text` are prerequisites for `font_ready` (they may be independent).  
- No evidence rules out that `install_pdf` could succeed if its dependencies were installed first.  

**Observations from Trajectory:**  
- Steps 1–2: `install_glyph` and `install_font` were valid, but `glyph_ready` was irrelevant to the required `font_ready`.  
- Step 4: `install_pdf` failed due to a missing prerequisite, demonstrating the risk of installing components outside the required output’s dependency chain.  

**Alternative Explanations Preserved:**  
- `install_glyph` and `install_text` might be optional for unrelated tasks.  
- `pdf_ready` could require additional components (e.g., `layout`, `export`) not tested here.  

**Conclusion:** Prioritize installing only the components directly required for the target output (`font_ready` in this case) and avoid speculative installations that may trigger hidden dependencies.
</trajectory_skill>

<trajectory_skill id="CU09-R06">


### Provisional Skill: Prerequisite Validation for Component Installation

**Supported Rules**  
1. **Prerequisite Dependency**: Installing a component (e.g., `install_print`) requires all its prerequisites to be already present in `available_outputs`. The failure to install `print_ready` (observed in step 5) confirms that at least one prerequisite was missing when the action was attempted.  
2. **Order Independence**: Independent legal installations (e.g., `install_font`, `install_layout`) can be reordered, but prerequisite dependencies must be resolved before attempting installations that depend on them.  

**Applicability**  
- **Observed**: The trajectory shows that installing `print_ready` failed due to a "missing_processing_prerequisite," even though `layout_ready` was already present. This implies that `print_ready` depends on components not installed (e.g., `export_ready`, `raster_ready`, or others not in `available_outputs`).  
- **Untested Possibility**: The specific prerequisites for `print_ready` (or other components) are not explicitly defined in the tool descriptions. Alternative explanations could involve dependencies on uninstalled components or implicit ordering rules.  

**Unresolved Cases**  
- The exact prerequisites for components like `print_ready` are not documented in the tool specifications.  
- The system does not explicitly list dependencies, requiring inference from failed attempts (e.g., step 5).  

**Preserved Inputs**  
- `starting_stock` includes `runtime_ready`, which is reused in all steps.  
- The required output `glyph_ready` is achieved in step 1, but additional installations (e.g., `font`, `layout`, `text`) were performed unnecessarily, leading to wasted work units.  

**Conclusion**  
Always inspect `available_outputs` and verify prerequisites before installing components. The failure to install `print_ready` rules out its installation without untested dependencies, but alternative dependencies (e.g., `export_ready`, `raster_ready`) remain plausible.
</trajectory_skill>

<trajectory_skill id="CU09-R09">


### Provisional Skill: PDF Installation Dependency Sequence

**Supported Rules**  
The trajectory establishes that installing **Runtime**, **Glyph**, **Font**, and **Layout** prior to **PDF** is a valid sequence for achieving `pdf_ready`. These components were installed in order, with each step incrementally adding to `available_outputs`, culminating in `pdf_ready` being ready for submission. The successful task outcome confirms that this sequence satisfies the prerequisites for `pdf_ready` in this instance.

**Applicability**  
- **Prerequisite Inference**: The observed steps suggest that `pdf_ready` depends on prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `layout_ready`. These components were installed sequentially, and no irreversible failures occurred.  
- **Resource Constraints**: The work order used 5 installation calls and 5 work units, leaving sufficient resources for submission.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative sequences (e.g., installing `layout` after `pdf`) or subsets of components (e.g., omitting `glyph` or `font`) are not tested here. The evidence does not rule out their potential validity.  
- **Dependency Scope**: While this trajectory implies dependencies among the listed components, it does not confirm whether all listed components are strictly required or if some could be omitted or reordered in other scenarios.  

**Preserved Alternatives**  
- The evidence does not exclude the possibility that `pdf_ready` might depend on a different subset of components or that independent installations (e.g., `install_runtime` alone) could suffice under different conditions.  
- The single example cannot establish universal rules (e.g., "always install X before Y").  

This skill reflects the observed conditions and dependencies for this case while acknowledging the need for further testing to generalize.
</trajectory_skill>

<trajectory_skill id="CU09-R10">


### Provisional Skill: PDF Installation Dependency Check

**Observed Rule**:  
Installing `pdf_ready` requires unmet prerequisites beyond `runtime_ready`. The attempt to install `pdf_ready` after `font_ready` and `glyph_ready` failed with a "missing_processing_prerequisite" error, indicating dependencies not satisfied by the current `available_outputs`.

**Applicability**:  
- **Ruled Out**: Direct installation of `pdf_ready` without additional dependencies (e.g., `layout_ready`, `raster_ready`, or others not tested here).  
- **Untested Possibilities**:  
  - Whether installing `layout_ready` or `raster_ready` first would satisfy `pdf_ready` prerequisites.  
  - If `font_ready` and `glyph_ready` are optional or if their installation order affects `pdf_ready` dependencies.  

**Unresolved Cases**:  
- The exact prerequisites for `pdf_ready` are not explicitly documented in the tool descriptions.  
- Alternative installation sequences (e.g., `install_layout` → `install_pdf`) remain untested.  

**Preserved Inputs**:  
- `runtime_ready` is confirmed as a baseline requirement.  
- Independent operations like `inspect` and `submit_installation` are valid for status checks.  

**Goal Scope**:  
Focus on identifying and installing prerequisites for `pdf_ready` (e.g., `layout_ready`, `raster_ready`) before attempting its installation. Avoid voiding the image by reusing existing outputs (`runtime_ready`) and testing dependencies incrementally.
</trajectory_skill>

<trajectory_skill id="CU09-R13">


### Provisional Skill: Print Component Dependency Chain

**Observed Rule:**  
In this instance, installing the `print_ready` component required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`, and `raster_ready`. The successful submission occurred only after all these dependencies were explicitly installed in sequence.

**Applicability:**  
This suggests a possible dependency chain for `print_ready` in this specific case, where intermediate components (runtime, glyph, font, layout, PDF, raster) must be installed before `print_ready` can be completed. However, this does not confirm a universal rule, as the dependencies might vary across different work orders or configurations.

**Unresolved Cases:**  
- **Untested Possibility:** Other installation orders or subsets of components might achieve `print_ready` with fewer steps (e.g., skipping `pdf_ready` or `raster_ready`).  
- **Evidence-Ruled Out:** Installing `print_ready` directly without the observed prerequisites caused irreversible failure in this case, but this does not prove such an order is impossible in all contexts.

**Preserved Alternatives:**  
The trajectory does not test whether some components (e.g., `layout_ready`) are strictly necessary or if their installation could be omitted in other scenarios. Independent legal installations may allow reordering, but this case does not validate or invalidate that flexibility.  

**Key Constraint:**  
Submission (`submit_installation`) must occur only when all required outputs (e.g., `print_ready`) are explicitly listed in `available_outputs`, as confirmed by the terminal observation.
</trajectory_skill>