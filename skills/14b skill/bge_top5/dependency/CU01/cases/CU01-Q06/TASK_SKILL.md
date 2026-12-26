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

<trajectory_skill id="CU01-R13">


### Provisional Skill: Print Installation Sequence

**Observed Rule**:  
To achieve `print_ready`, installing `runtime_ready`, `glyph_ready`, and `raster_ready` prior to `print_ready` is a viable path. The trajectory shows these components were installed sequentially, followed by submission, resulting in task success.

**Applicability**:  
This sequence worked in this instance, but dependencies are not explicitly defined in the tool descriptions. The order may be coincidental or reflect hidden prerequisites not documented in the public context. Reuse of `runtime_ready`, `glyph_ready`, and `raster_ready` as prerequisites for `print_ready` is tentatively supported by this evidence.

**Unresolved Cases**:  
- No evidence confirms whether these components are mandatory prerequisites or if alternative paths (e.g., installing only `runtime_ready` and `print_ready`) could succeed.  
- The trajectory did not test skipping any of these steps, so their necessity remains unproven.  
- The role of `glyph_ready` and `raster_ready` in enabling `print_ready` is unverified and may be unrelated to the task.  

**Preserved Alternatives**:  
Other installation orders or subsets of components (e.g., `runtime_ready` → `print_ready`) might also succeed, but this case does not rule them out.
</trajectory_skill>

<trajectory_skill id="CU01-R14">


### Provisional Skill: Print Installation Prerequisites

**Supported Rules:**
- To achieve `print_ready`, the Print component must be installed directly. The trajectory shows that installing unrelated components (e.g., `export`) failed due to missing prerequisites, indicating that `print_ready` likely depends on no external components beyond its own installation.
- Installing components with unmet prerequisites (e.g., `install_export`) voids the image, confirming that dependencies must be explicitly satisfied before installation.

**Applicability:**
- The starting stock already included `runtime_ready`, which may be a prerequisite for other components but was not required for `print_ready` in this case.
- Independent installations (e.g., `font`, `glyph`, `raster`, `text`) did not block `print_ready`, suggesting they are not prerequisites for `print`.

**Unresolved Cases:**
- The exact dependencies for `print_ready` are not confirmed. While the trajectory rules out `export` as a viable path, it does not confirm whether `print` requires other components (e.g., `layout`, `preview`).
- Alternative explanations: The failure to install `export` may stem from missing dependencies unrelated to `print_ready`, but this does not invalidate the possibility that `print` could be installed directly.
</trajectory_skill>

<trajectory_skill id="CU01-R16">


### Provisional Skill: Dependency Resolution for Component Installation

**Observed Rules:**
- Installing a component (e.g., `install_pdf`) requires prerequisite components to be already installed. In this case, attempting `install_pdf` failed with a "missing_processing_prerequisite" error, indicating a dependency (likely `layout_ready` or `export_ready`, not present in available_outputs) was unmet.
- The required output (`raster_ready`) was achieved in step 4, but subsequent installations (e.g., `install_screen`, `install_pdf`) introduced unnecessary risks. The work order ended due to the irreversible failure of `install_pdf`.

**Applicability:**
- Always verify prerequisites for a component before installation. For example, `install_pdf` may depend on `layout_ready` or `export_ready`, which were never installed in this trajectory.
- Avoid installing components beyond the minimal set required for `required_output` (here, `raster_ready`). Installing extraneous components (e.g., `screen_ready`, `pdf_ready`) increases the risk of violating dependencies or exhausting work units.

**Unresolved Cases:**
- The exact prerequisites for `install_pdf` (or other components) are not explicitly documented in the tool descriptions. This trajectory only confirms that at least one prerequisite was missing, but does not rule out other possibilities (e.g., `runtime_ready` alone might not suffice for `pdf_ready`).
- Alternative explanations: The failure could stem from a missing resource (e.g., `base_worksheets`) or an invalid installation order unrelated to direct dependencies (e.g., `install_screen` interfering with `install_pdf`).

**Preserved Inputs/Operations:**
- `install_glyph`, `install_font`, `install_text`, and `install_raster` were valid and contributed to `raster_ready` without errors. Reuse these if required for similar tasks.
</trajectory_skill>