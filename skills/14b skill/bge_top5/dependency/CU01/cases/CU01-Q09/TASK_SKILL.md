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

<trajectory_skill id="CU01-R02">


### Provisional Skill: Export Dependency Identification

**Observed Conditions**  
- Installing `export_ready` failed with "missing_processing_prerequisite" after installing `glyph_ready` and `raster_ready`, despite `runtime_ready` being present in starting_stock.  
- The failure occurred when attempting `install_export` directly, suggesting a dependency not satisfied by the installed components.  

**Established Rules**  
- **Export requires a prerequisite not met in this case.** The trajectory confirms that installing `export_ready` alone is insufficient; an untested dependency (e.g., `layout_ready`, `pdf_ready`, or another component) likely must be installed first.  
- **Installation order matters for dependencies.** Installing `raster_ready` before `export_ready` did not resolve the prerequisite issue, implying a specific sequence or additional component is required.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out:** `runtime_ready` alone is insufficient for `export_ready` (as `runtime_ready` was already present but the failure occurred).  
- **Untested:** Whether `layout_ready`, `pdf_ready`, or another component is required as a prerequisite for `export_ready`.  

**Alternative Explanations**  
- The missing prerequisite could be a component not listed in the available_outputs (e.g., a hidden dependency).  
- The dependency might require a specific installation order (e.g., `layout_ready` must precede `export_ready`).  

**Actionable Insight**  
To fulfill `export_ready`, identify and install the untested prerequisite component(s) before attempting `install_export`. Prioritize components like `layout_ready` or `pdf_ready` based on typical dependency hierarchies.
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