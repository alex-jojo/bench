<trajectory_skill id="CU01-R01">


### Provisional Skill: Component Installation Order for Export Readiness

**Observed Rule**:  
The Export component requires prior installation of Runtime, Glyph, Font, Text, Layout, and PDF components in the observed sequence. The trajectory shows these installations occurred in a specific order before Export was installed, suggesting potential dependencies (e.g., Runtime as a base layer, PDF as a prerequisite for Export).

**Applicability**:  
- Install components in a sequence that builds foundational layers (Runtime, Glyph, Font, Text) before higher-level dependencies (Layout, PDF).  
- Ensure all components listed in `available_outputs` are installed before attempting Export.  
- Submit only when `export_ready` is confirmed via inspection.  

**Unresolved Cases**:  
- No evidence confirms whether components like `preview_ready` or `print_ready` are required for Export.  
- Alternative installation orders (e.g., skipping `glyph_ready` or `text_ready`) are untested and could be valid if dependencies differ.  
- The example does not rule out parallel installation of independent components (e.g., `font_ready` and `raster_ready`).  

**Preserved Explanations**:  
- The observed sequence may reflect supplier-specific dependencies, not universal rules.  
- A failed attempt to install Export before PDF would invalidate the image, but this was not tested here.  
- Work units and call limits constrain optimal ordering but are not directly tied to technical dependencies.
</trajectory_skill>

<trajectory_skill id="CU01-R06">


### Provisional Skill: Glyph Installation Prerequisite Check

**Supported Rules:**  
- Installing a component with unmet prerequisites (e.g., `install_preview` after `glyph_ready`) **voids the image** and ends the order.  
- Dependencies for components like `preview_ready` are not explicitly listed but must be inferred from failure conditions.  

**Applicability:**  
- The trajectory shows that `install_preview` failed due to a "missing_processing_prerequisite," indicating that `preview_ready` depends on unmet conditions (e.g., missing components or order constraints).  
- The required output `glyph_ready` was achieved, but the attempt to install `preview_ready` triggered irreversible failure, suggesting dependencies beyond `glyph_ready` exist for `preview`.  

**Unresolved Cases:**  
- The exact prerequisites for `preview_ready` are unspecified. Alternative explanations include missing components (e.g., `layout_ready`, `raster_ready` not being sufficient) or installation order constraints.  
- The evidence rules out installing `preview` without resolving its prerequisites but does not confirm what those prerequisites are.  

**Preserved Inputs/Operations:**  
- `install_glyph` succeeded, confirming `glyph_ready` is achievable independently.  
- Independent installations (`install_raster`, `install_font`, `install_text`) did not trigger failure, suggesting they are not prerequisites for `preview`.  

**Goal Scope:**  
- Focus on delivering `glyph_ready` without unnecessary steps. Avoid speculative installations (e.g., `preview`) unless prerequisites are confirmed via `inspect`.
</trajectory_skill>

<trajectory_skill id="CU01-R08">


### Provisional Skill: Layout Installation Prerequisites

**Supported Rule:**  
The `install_layout` tool can be executed independently once `runtime_ready` is present, without requiring prior installation of components like `preview_ready`. Observations confirm `layout_ready` was successfully produced in step 4, achieving the required output for the task.

**Applicability:**  
- **Confirmed Independence:** The trajectory shows `layout_ready` was achieved after installing `glyph`, `font`, and `text`, but these were not prerequisites for `layout_ready` (as the task succeeded at step 4 before installing `raster` or `preview`).  
- **Invalidated Dependency:** The failed `install_preview` attempt (step 6) was unnecessary and caused the episode to end, but no prerequisite relationship between `preview_ready` and `layout_ready` exists in the tool definitions or observed steps.

**Unresolved Cases:**  
- **Alternative Dependencies:** The rules do not explicitly list dependencies for `install_layout`, so other untested components (e.g., `raster_ready`) might theoretically be prerequisites in different scenarios. However, this case demonstrates they are not required here.  
- **Submission Timing:** The order ended due to the failed `install_preview` step, but the required `layout_ready` was already met in step 4. Future tasks should submit immediately upon achieving the target output to avoid unnecessary actions.

**Preserved Inputs/Operations:**  
- Reuse `runtime_ready` from `starting_stock`.  
- Submit after `layout_ready` is available, regardless of other components.  
- Avoid installing components with no dependency link to the required output.
</trajectory_skill>

<trajectory_skill id="CU01-R11">


### Provisional Skill: Preview Installation Dependency Chain

**Observed Rule:**  
To achieve `preview_ready`, the trajectory required installing **Runtime**, **Glyph**, **Font**, **Text**, and **Screen** components in sequence before installing **Preview**. These intermediate components were necessary prerequisites for the final `preview_ready` output, as evidenced by the incremental availability of outputs after each installation step.

**Applicability:**  
This sequence suggests a dependency chain where `preview_ready` depends on prior installation of Runtime, Glyph, Font, Text, and Screen. The work order succeeded only after all these components were installed, implying they are required for Preview to function.

**Unresolved Cases:**  
- **Untested Possibility:** Could `preview_ready` be achieved with fewer components (e.g., skipping Glyph or Text)? The evidence does not rule this out, as alternative installation paths were not attempted.  
- **Ruled Out:** Installing Preview before Runtime, Glyph, Font, Text, or Screen would have voided the image (as per rules), but this was not tested here.  

**Preserved Alternatives:**  
The trajectory does not confirm whether these dependencies are universal or specific to this instance. Other configurations (e.g., reordering components, omitting non-critical ones) remain plausible but unvalidated.  

**Key Constraint:**  
Installation order matters: components must be installed in a sequence that satisfies prerequisites. Reusing already-ready outputs (e.g., `runtime_ready`) avoids redundant work.  

**Goal Scope:**  
Focus on installing only the missing components needed for `preview_ready`, as per the work order. Submission occurs only when all required outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU01-R12">


### Provisional Skill: Preview Prerequisite Dependency  
**Observations:**  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error after installing `glyph_ready`, `font_ready`, and `text_ready`.  
- The `runtime_ready` was already present in the starting stock.  
- No other components (e.g., `layout_ready`) were installed prior to `preview_ready`.  

**Supported Rule:**  
In this case, `preview_ready` requires a prerequisite not satisfied by the installed components (`glyph`, `font`, `text`, `runtime`). The failure implies a dependency on an uninstalled component (e.g., `layout_ready` or another untested prerequisite).  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The absence of `layout_ready` (or similar components) as a direct cause of the failure, based on the observed sequence.  
- **Untested:** Whether alternative prerequisites (e.g., `raster_ready`, `export_ready`) or a different installation order could resolve the dependency.  

**Alternative Explanations Preserved:**  
- The failure might stem from an untested interaction between multiple prerequisites or a missing component not listed in the trajectory.  
- The dependency graph for `preview_ready` is not fully determined by this single example.  

**Applicability:**  
Future tasks should infer that `preview_ready` may depend on uninstalled components (e.g., `layout_ready`) and test this hypothesis before attempting installation.
</trajectory_skill>