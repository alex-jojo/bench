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

<trajectory_skill id="CU01-R20">


### Provisional Skill: Text Installation Prerequisites and Submission Timing

**Supported Rules:**
- To achieve `text_ready`, install the `text` component **after** ensuring `runtime_ready` is present (already supplied in starting_stock).
- Installing `font` and `glyph` before `text` may be optional or preparatory, but they did not block `text` installation in this case.
- **Do not install unrelated components** (e.g., `pdf`) unless explicitly required for the target output. Such installations risk voiding the image due to unmet prerequisites.

**Applicability:**
- This applies to work orders targeting `text_ready` where `runtime_ready` is already available.
- Submission should occur **immediately after** `text_ready` is achieved (e.g., after Step 3 in the trajectory) to avoid unnecessary actions that could trigger irreversible failures.

**Unresolved Cases:**
- It is unclear whether `font` and `glyph` are actual prerequisites for `text` or if their installation was coincidental. The evidence does not confirm a dependency chain between them.
- The failure in Step 4 (installing `pdf`) was unrelated to the target output and likely a result of an incorrect assumption about required components.

**Alternative Explanations:**
- The `font` and `glyph` installations might have been redundant but harmless in this case.
- The installer may have misunderstood the required output, leading to an unnecessary `pdf` installation.
</trajectory_skill>