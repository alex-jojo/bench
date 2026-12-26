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

<trajectory_skill id="CU01-R03">


### Provisional Skill: Font Installation Dependency

**Observed Rule**:  
To achieve `font_ready`, installing `runtime_ready` and `glyph_ready` prior to `font_ready` is effective in this case. The trajectory shows sequential installation of `install_runtime` → `install_glyph` → `install_font` succeeded in delivering the required output.

**Applicability**:  
This suggests a possible implicit dependency chain: `font_ready` may require `runtime_ready` and `glyph_ready` as prerequisites. However, the public tool descriptions do not explicitly document these dependencies, so this remains a provisional inference based on this single successful episode.

**Unresolved Cases**:  
- **Untested Possibility**: Font installation might not require `runtime` or `glyph` in other scenarios (e.g., if starting_stock already includes them).  
- **Evidence-Ruled-Out Case**: Installing `font` without prior `runtime` or `glyph` would fail here (as attempted installation with missing prerequisites voids the image), but this is not confirmed universally.  

**Alternative Explanations**:  
The observed sequence could reflect arbitrary ordering (e.g., `runtime` and `glyph` were installed for unrelated reasons). Without explicit dependency rules, other valid paths (e.g., installing only `font` directly) remain theoretically possible but untested here.  

**Preserved Inputs**:  
- `install_runtime`, `install_glyph`, and `install_font` are independent tools.  
- `submit_installation` is used only after all required outputs (`font_ready`) are confirmed.  

**Goal Scope**:  
Focus on minimal calls to meet `font_ready`, reusing outputs like `runtime_ready` and `glyph_ready` if already available.
</trajectory_skill>

<trajectory_skill id="CU01-R04">


### Provisional Skill: Font Installation Dependency

**Supported Rule**:  
Installing the Font component (`install_font`) succeeds when the Glyph component (`glyph_ready`) and Runtime (`runtime_ready`) are already present. This was observed in the trajectory where `install_glyph` was executed before `install_font`, enabling `font_ready` without voiding the image.

**Applicability**:  
- **Confirmed Prerequisite**: Glyph (`glyph_ready`) is required for Font installation.  
- **Confirmed Base**: Runtime (`runtime_ready`) is a pre-existing requirement (from `starting_stock`).  

**Unresolved Cases**:  
- The attempt to install PDF failed due to a "missing_processing_prerequisite," but the specific dependency is unknown. This could involve untested components (e.g., Layout, Export) or a missing sequence.  
- The evidence does not rule out alternative dependencies for PDF (e.g., requiring both Glyph and Text, or a different order).  

**Preserved Alternatives**:  
- The failure to install PDF does not invalidate the Font installation logic.  
- Other components (e.g., `install_text`, `install_layout`) may have independent or overlapping dependencies not tested in this case.  

**Observations**:  
- `install_glyph` → `glyph_ready` (valid).  
- `install_font` → `font_ready` (valid, with `glyph_ready` and `runtime_ready`).  
- `install_pdf` → `candidate_void` (invalid, but no explicit error details).  

**Conclusion**:  
Font installation requires Glyph and Runtime. PDF’s failure highlights unresolved dependencies, but this does not override the confirmed Font rule. Future tasks should test PDF’s prerequisites independently.
</trajectory_skill>

<trajectory_skill id="CU01-R05">


### Provisional Skill: Glyph Installation Prerequisite Inference

**Supported Rule:**  
Installing the `Runtime` component before `Glyph` is a viable sequence for achieving `glyph_ready`, as observed in this trajectory. The successful installation of `glyph_ready` followed `runtime_ready`, suggesting a possible implicit dependency or preparatory step for Glyph installation.

**Applicability:**  
- **Observations:** The trajectory shows `install_runtime` was executed first, producing `runtime_ready`, which was available when `install_glyph` was called. This sequence succeeded without voiding the image, implying `Runtime` may be a prerequisite or enabler for `Glyph` installation.  
- **Evidence Rules Out:** Attempting to install `Glyph` directly without first installing `Runtime` (as in this case, where `Runtime` was installed first) would likely fail, based on the successful outcome here. However, this is inferred from the single example and not explicitly stated in tool dependencies.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `Glyph` be installed independently of `Runtime` if other prerequisites (e.g., `Layout`, `Raster`) are present? This trajectory does not test this.  
- **Alternative Explanations:** `Runtime` may not be a strict prerequisite but was coincidentally installed first. The success could depend on other unobserved factors (e.g., resource allocation, tool interactions).  

**Preserved Scope:**  
Focus on installing only the components required for `glyph_ready`, reusing outputs like `runtime_ready` if available. Avoid installing components with missing prerequisites (e.g., `Glyph` without `Runtime` if dependency exists). Submit once `glyph_ready` is confirmed.  

**Note:** This rule is provisional and derived from a single example. Further testing is required to confirm if `Runtime` is universally required for `Glyph` installation.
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

<trajectory_skill id="CU01-R07">


### Provisional Skill: Layout Installation Sequence

**Supported Rules:**  
- To achieve `layout_ready`, the trajectory shows a sequence of installations: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout`, followed by `submit_installation`. This sequence successfully delivered the required output without voiding the image.  
- The observations establish that installing `Runtime`, `Glyph`, `Font`, and `Text` prior to `Layout` was valid in this case, implying potential dependencies or prerequisites for `Layout`.  

**Applicability:**  
- This sequence is applicable when the starting stock has no pre-installed components and the required output is `layout_ready`. It aligns with the rule to "install only the missing components needed for required_output," as all intermediate outputs (`runtime_ready`, `glyph_ready`, etc.) were newly added.  

**Unresolved Cases:**  
- **Untested Possibility:** Some earlier components (e.g., `Font`, `Text`) might not be strictly required for `Layout`, but their inclusion in this case does not rule out alternative paths.  
- **Evidence-Ruled-Out Cases:** Installing `Layout` directly without prior installations would have failed here, as the trajectory explicitly required the preceding steps.  

**Alternative Explanations:**  
- The order of independent installations (e.g., `Glyph` before `Font`) may be reorderable, as the instructions permit reordering "independent legal installations."  
- The necessity of `Runtime` as a prerequisite for `Layout` is inferred but not explicitly documented in the tool definitions.  

**Preserved Inputs/Constraints:**  
- The work order required minimal calls and submission only when `layout_ready` was achieved.  
- The use of `inspect` was not needed here, as the trajectory proceeded without ambiguity.  

This skill reflects the observed dependencies in this instance while acknowledging that single-case evidence cannot confirm universal rules.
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

<trajectory_skill id="CU01-R09">


### Provisional Skill: PDF Installation Dependency Chain

**Observed Rule:**  
The trajectory establishes that installing `pdf_ready` requires prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready`. These components were installed sequentially before `install_pdf` succeeded, and no intermediate failures occurred. The successful submission after `pdf_ready` confirms that all prerequisites were met.

**Applicability:**  
This sequence suggests a dependency chain where `pdf_ready` depends on the prior availability of runtime, glyph, font, text, and layout components. The order of installation in this case (Runtime → Glyph → Font → Text → Layout → PDF) may be one valid path, but the instructions allow for reordering of "independent legal installations," implying alternative sequences could exist if dependencies are not strictly linear.

**Unresolved Cases:**  
- **Untested Possibilities:** Other installation orders (e.g., skipping `glyph_ready` or `text_ready`) might still succeed if those components are not actual prerequisites. This example cannot confirm or deny their necessity.  
- **Evidence-Ruled-Out Cases:** Installing `pdf_ready` without the listed components would have voided the image (as per rules), but this was not tested here. The trajectory confirms that the observed sequence satisfies dependencies for this instance.  

**Preserved Alternatives:**  
The rules allow for reordering of independent components. For example, `install_font` and `install_glyph` might be swapped if they are not strictly dependent. However, the success of this trajectory supports the provisional rule that `pdf_ready` requires the full chain of prior installations.
</trajectory_skill>

<trajectory_skill id="CU01-R10">


### Provisional Skill: PDF Installation Dependency on Layout Component

**Supported Rule**:  
The `install_pdf` tool requires the `layout_ready` component to be installed before attempting PDF installation. This is inferred from the failure of the PDF installation step (step 4) despite `glyph_ready` and `raster_ready` being present, indicating a missing prerequisite not covered by the installed components.

**Applicability**:  
- **Observed**: Installing `pdf_ready` failed with "missing_processing_prerequisite" after `glyph_ready` and `raster_ready` were installed, but `layout_ready` was not part of the available outputs.  
- **Implied Dependency**: The PDF component likely depends on `layout_ready` (or another untested component) as a prerequisite, which was not installed in this trajectory.  

**Unresolved Cases**:  
- **Untested Possibility**: The failure might instead depend on an uninstalled component like `font_ready` or `export_ready`, or a different order of installation (e.g., `layout` first).  
- **Evidence-Ruled-Out**: The failure was not due to insufficient work units, duplicate installation, or invalid action format (as per observations).  

**Actionable Insight**:  
To successfully install `pdf_ready`, ensure `layout_ready` (or other untested dependencies) is installed first. Reuse existing `runtime_ready` and avoid redundant installations.  

**Preserved Alternatives**:  
Other dependencies (e.g., `font`, `export`) or installation sequences may also resolve the prerequisite issue, but this trajectory confirms `layout_ready` is a critical missing link.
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

<trajectory_skill id="CU01-R15">


### Provisional Skill: Raster Installation Dependency Chain

**Observed Rule:**  
To achieve `raster_ready`, the sequence `install_runtime` → `install_glyph` → `install_raster` was necessary in this case. The trajectory shows that installing `raster` required prior installation of `runtime` and `glyph`, even though dependencies are not explicitly documented in the tool definitions.

**Applicability:**  
This sequence applies when starting from a blank image (`starting_stock` contains no outputs) and targeting `raster_ready`. The steps suggest implicit prerequisites: `runtime` (likely a base dependency) and `glyph` (possibly a rendering or processing intermediary).

**Unresolved Cases:**  
- **Untested Possibility:** Could `raster_ready` be achieved by installing only `runtime` and `raster` (skipping `glyph`)? The evidence does not rule this out.  
- **Evidence-Ruled-Out Case:** Installing `raster` before `runtime` or `glyph` would fail here, as the trajectory shows that attempting `install_raster` without prior `runtime`/`glyph` would void the image (though this was not tested directly in this case).  

**Alternative Explanations:**  
- `glyph` might not be a universal prerequisite for `raster` but was required here due to the initial blank state.  
- The order of `runtime` → `glyph` → `raster` could be coincidental or specific to this supplier’s locked release configuration.  

**Preservation of Scope:**  
Focus on installing only components required for `raster_ready`, reusing outputs where possible. Avoid assumptions about dependencies beyond this trajectory.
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

<trajectory_skill id="CU01-R17">


### Provisional Skill: Screen Installation Sequence

**Supported Rules:**  
- To achieve `screen_ready`, install **Runtime**, **Glyph**, **Font**, **Text**, and **Screen** in sequence.  
- Submit only after all required outputs (`screen_ready`) are explicitly listed in `available_outputs`.  
- Installation order may reflect implicit dependencies (e.g., `runtime_ready` precedes `screen_ready`).  

**Applicability:**  
- This sequence worked for the target `screen_ready` in this instance.  
- Reuse of prior outputs (e.g., `runtime_ready`) is required for subsequent installations.  

**Unresolved Cases:**  
- No evidence confirms whether components like `Glyph` or `Font` are strictly required for `screen_ready` (alternative paths untested).  
- Dependency hierarchies (e.g., `Text` → `Screen`) are inferred but not explicitly documented in the task context.  

**Observations from Trajectory:**  
- Step 1: `install_runtime` → `runtime_ready` (prerequisite inferred).  
- Steps 2–4: Installed `Glyph`, `Font`, `Text` (order may be flexible).  
- Step 5: `install_screen` → `screen_ready` (final required output).  
- Step 6: Submission succeeded after all dependencies were met.  

**Note:** A single trajectory cannot confirm universal dependencies. Alternative installations (e.g., skipping `Glyph`) remain untested but are not ruled out by this evidence.
</trajectory_skill>

<trajectory_skill id="CU01-R18">


### Provisional Skill: Screen Installation Prerequisite

**Supported Rule:**  
Installing the `Screen` component requires the `Layout` component to be installed first. This is inferred from the failure of the `install_screen` action in the trajectory, which occurred despite prior installation of `Glyph` and `Raster`, but without `Layout` being present in `available_outputs`.

**Observations:**  
- The attempt to install `screen_ready` resulted in `candidate_void` with the reason `missing_processing_prerequisite`.  
- At the time of the failed `install_screen` action, `available_outputs` included `glyph_ready`, `raster_ready`, and `runtime_ready`, but not `layout_ready`.  
- No prior installation of `Layout` was recorded in `episode_completed_operations`.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** `Screen` cannot be installed without `Layout` being installed first (based on this failure).  
- **Untested:** Whether other components (e.g., `Font`, `Text`) might also be prerequisites for `Screen` in different configurations.  

**Alternative Explanations Preserved:**  
- The dependency graph may involve additional components not directly observed here.  
- The `missing_processing_prerequisite` could theoretically relate to untested dependencies (e.g., `Runtime` alone might not suffice for `Layout` installation).  

**Applicability:**  
This rule applies to work orders requiring `screen_ready` when `layout_ready` is not already present in `starting_stock`. Reordering installations to prioritize `Layout` before `Screen` is recommended to avoid voiding the image.  

**Goal Scope:**  
Focus on resolving dependencies for `Screen` by ensuring `Layout` is installed first, while preserving flexibility for other potential prerequisites.
</trajectory_skill>

<trajectory_skill id="CU01-R19">


### Provisional Skill: Text Installation Dependency Chain

**Observed Rule**:  
To achieve `text_ready`, the trajectory required installing `runtime_ready`, `glyph_ready`, and `font_ready` sequentially before installing `text_ready`. The successful submission after these steps implies that these components are prerequisites for `text_ready` in this context.

**Applicability**:  
This sequence was necessary to avoid irreversible failure, as installing `text_ready` without prior installation of `runtime_ready`, `glyph_ready`, and `font_ready` would have voided the image (per the rule against installing with missing prerequisites). The order of installation (Runtime → Glyph → Font → Text) was followed here, though reordering may be permissible if dependencies are satisfied.

**Unresolved Cases**:  
- **Untested Possibility**: Could `text_ready` be installed with fewer prerequisites (e.g., only `runtime_ready`)? The evidence does not rule this out, as the dependency structure is not explicitly defined in the tool descriptions.  
- **Alternative Explanations**: The installation of `glyph_ready` and `font_ready` might have been coincidental or part of a broader system requirement not tied directly to `text_ready`. The trajectory does not confirm whether these components are strictly required or merely beneficial.

**Preserved Scope**:  
Focus on installing only components explicitly required for `text_ready` (e.g., `runtime_ready`), while treating `glyph_ready` and `font_ready` as potentially optional or context-dependent. Reuse completed outputs to minimize calls.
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