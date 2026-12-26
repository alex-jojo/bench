<trajectory_skill id="CU09-R01">


### Provisional Skill: Export Dependency Chain Installation

**Observed Rule:**  
To achieve `export_ready`, the trajectory demonstrates that installing `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `pdf_ready` in sequence (with no prior `export_ready`) enables successful `install_export`. This suggests a dependency chain where `export` requires prior completion of these components.

**Applicability:**  
- **Confirmed Dependencies:** The trajectory rules out installing `export` without first installing `runtime`, `glyph`, `font`, `layout`, and `pdf`. These components were installed in order before `export`, and their cumulative availability preceded the successful `install_export`.  
- **Untested Possibilities:** Alternative installation orders (e.g., reordering `font` and `layout`) or skipping non-critical components (e.g., `glyph`) remain untested. The evidence does not confirm whether all listed components are strictly required or if some are redundant.  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The tools do not explicitly define prerequisites. While the trajectory implies dependencies, the rules do not mandate them. A different sequence (e.g., installing `pdf` after `export`) might fail or succeed depending on unobserved constraints.  
- **Minimalism vs. Redundancy:** The trajectory installs all components sequentially, but the problem allows reordering independent installations. It is unclear if fewer components could suffice or if the order is strictly enforced by hidden rules.  

**Preserved Alternatives:**  
- Installing `export` directly first (without prior components) would likely fail, but this was not tested.  
- Some components (e.g., `glyph`) might be optional if not required by `export`’s hidden dependencies.  

**Action Guideline:**  
Install components in a sequence that cumulatively enables `export_ready`, reusing outputs where possible. Prioritize `runtime` and `pdf` as potential foundational steps, but validate assumptions with inspection if resources permit.
</trajectory_skill>

<trajectory_skill id="CU09-R02">


### Provisional Skill: Export Prerequisite Dependency

**Observed Conditions**  
- The Export component (`install_export`) failed with a `missing_processing_prerequisite` error after installing `glyph_ready` and `font_ready`, despite `runtime_ready` being present in the starting stock.  
- The installation sequence included unrelated components (Glyph, Font) before Export, suggesting a dependency chain not explicitly documented in the rules.  

**Supported Rules**  
- **Prerequisite Dependency**: Export requires unmet prerequisites beyond `runtime_ready`. The failure indicates a missing dependency (e.g., Layout, PDF, or another component) that was not installed.  
- **Single-Use Installation**: Installing Export after invalidating the image via an incorrect sequence permanently ended the order, as per the "installation voids the image" rule.  

**Unresolved Cases**  
- **Untested Possibility**: Export might depend on a specific combination of components (e.g., `layout_ready` + `font_ready`).  
- **Alternative Explanations**: The failure could stem from a missing indirect dependency (e.g., `raster_ready` or `screen_ready`) or a rule requiring components to be installed in a specific order.  

**Actionable Insight**  
Prioritize installing Export’s prerequisites (e.g., Layout, PDF) before attempting `install_export`, ensuring all dependencies are met. Avoid installing unrelated components if they do not contribute to the required output.
</trajectory_skill>

<trajectory_skill id="CU09-R03">


### Provisional Skill: Font Installation Dependency Chain

**Observed Rule**:  
To achieve `font_ready`, installing `runtime_ready` and `glyph_ready` first is necessary. The trajectory shows that installing `install_runtime` (step 1), followed by `install_glyph` (step 2), and then `install_font` (step 3) succeeded without voiding the image. This implies a potential dependency chain: **Runtime → Glyph → Font**.

**Supported Applicability**:  
- Installing `font_ready` directly without prior installation of `runtime_ready` or `glyph_ready` would likely fail (evidence rules this out, as such an attempt would void the image per instructions).  
- The order of installing `runtime` and `glyph` may be independent (both were installed before `font`), but their completion was prerequisites for `font`.

**Unresolved Cases**:  
- No evidence confirms whether `runtime` and `glyph` are strictly required for `font_ready` (e.g., could `font` install directly if `runtime`/`glyph` were already present?).  
- Alternative paths (e.g., installing `glyph` before `runtime`) are untested in this case.  

**Preserved Alternatives**:  
- The dependency chain is inferred from this single successful example but cannot be generalized as an "always" rule.  
- Other components (e.g., `export`, `pdf`) may have unrelated dependencies not observed here.  

**Key Constraint**:  
Installation attempts must avoid redundant or prerequisite-missing steps to prevent image voiding. Inspection of `available_outputs` is critical to confirm readiness before proceeding.
</trajectory_skill>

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

<trajectory_skill id="CU09-R05">


### Provisional Skill: Glyph Installation Dependency

**Observed Rule**:  
To achieve `glyph_ready`, install `runtime_ready` first. The trajectory shows that installing `install_runtime` (producing `runtime_ready`) was performed before `install_glyph`, which succeeded. This suggests a potential prerequisite relationship between Runtime and Glyph components, as installing Glyph without prior Runtime might risk voiding the image (per instructions).

**Applicability**:  
- **Supported**: The observed sequence (`install_runtime` → `install_glyph` → `submit_installation`) completed successfully, implying Runtime may be a required prerequisite for Glyph.  
- **Unresolved**: The instructions do not explicitly list dependencies between components. This rule is inferred from the single successful example and may not generalize to all cases.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether Glyph could be installed independently of Runtime (e.g., if Runtime was already supplied in `starting_stock`).  
- **Ruled Out**: Installing Glyph without first ensuring Runtime is available would likely fail (as per the "missing prerequisite" rule), but this was not directly tested in this trajectory.  

**Preserved Alternatives**:  
Other dependencies (e.g., `font_ready` or `layout_ready`) might also be prerequisites for Glyph, but no evidence exists to confirm or refute this. Always verify prerequisites via `inspect` before installing components.  

**Goal Scope**:  
Focus on minimal steps to deliver `glyph_ready`. Reuse `runtime_ready` if already present; otherwise, install it first. Submit only when `glyph_ready` is confirmed.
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

<trajectory_skill id="CU09-R07">


### Provisional Skill: Layout Installation Sequence

**Supported Rules & Observations**  
- To achieve `layout_ready`, the trajectory shows that **Runtime**, **Glyph**, and **Font** must be installed in sequence before installing **Layout**.  
- Each installation step was successful and did not void the image, indicating no immediate conflicts.  
- The order `install_runtime → install_glyph → install_font → install_layout` was used, but the public instructions allow reordering of independent legal installations.  

**Applicability**  
- This sequence is inferred from the successful outcome of this episode. However, **dependencies are not explicitly defined** in the tool descriptions. The observed order may reflect implicit prerequisites (e.g., Runtime as a foundational component) or a chosen strategy.  

**Unresolved Cases**  
- **Untested Possibility**: Could `layout_ready` be achieved with a different order (e.g., installing Font before Glyph)? The evidence does not rule this out.  
- **Alternative Explanations**: The success might depend on the specific supplier-locked releases or unmentioned dependencies.  

**Preserved Inputs & Scope**  
- Focus on installing only the components required for `layout_ready` (as per `required_output`).  
- Reuse completed outputs (e.g., `runtime_ready` was reused in subsequent steps).  

**Key Constraint**  
- A single example (this trajectory) does not establish an *always* rule. Future tasks must validate whether other sequences (e.g., skipping Glyph) would also succeed.
</trajectory_skill>

<trajectory_skill id="CU09-R08">


### Provisional Skill: Layout Installation Prerequisites

**Supported Rules:**  
- To achieve `layout_ready`, install `glyph`, `font`, and `text` in sequence before installing `layout`.  
- Installing `layout` consumes 1 work unit and adds `layout_ready` to `available_outputs`.  
- Submit immediately after `layout_ready` is achieved to avoid unnecessary steps (e.g., `install_screen` or `install_export`).  

**Applicability:**  
- The trajectory confirms that `layout_ready` depends on prior installation of `glyph`, `font`, and `text` (steps 1–4).  
- The attempt to install `export` failed due to a missing prerequisite (not explicitly identified in the evidence), but this does not rule out other dependencies for `export` (e.g., `runtime_ready` or `layout_ready`).  

**Unresolved Cases:**  
- The exact prerequisite(s) for `install_export` remain untested in this instance.  
- Whether reordering installations (e.g., skipping `screen` or `export`) could have avoided the failure is unproven.  

**Observations:**  
- Steps 1–4 (installing `glyph`, `font`, `text`, `layout`) succeeded without voiding the image.  
- The terminal failure at step 6 (`install_export`) indicates a missing prerequisite, but this does not invalidate the prior steps.  

**Alternative Explanations:**  
- The task could have been completed at step 4 (after `layout_ready` was achieved) without further installations.  
- The `export` failure may have been avoidable if `submit_installation` had been called earlier.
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

<trajectory_skill id="CU09-R11">


### Provisional Skill: Preview Installation Sequence

**Supported Rule:**  
To achieve `preview_ready`, the following components must be installed in sequence:  
1. `install_runtime`  
2. `install_glyph`  
3. `install_font`  
4. `install_text`  
5. `install_screen`  
6. `install_preview`  

**Applicability:**  
- Each installation step in the sequence added the corresponding output to `available_outputs` without voiding the image.  
- The final submission succeeded only after all prerequisites (Runtime, Glyph, Font, Text, Screen) were installed before Preview.  
- The order reflects a valid dependency chain inferred from the trajectory, though reordering may be permissible if dependencies are met.  

**Unresolved Cases:**  
- **Untested Possibility:** Some components (e.g., `glyph_ready`, `font_ready`) might not be strictly required for `preview_ready`, but their inclusion in this trajectory does not confirm redundancy.  
- **Evidence-Ruled-Out Possibility:** Installing `preview_ready` without prior installation of Runtime, Glyph, Font, Text, or Screen would void the image (implied by the irreversible failure rule, though not explicitly tested here).  

**Alternative Explanations Preserved:**  
- The dependency graph could involve overlapping prerequisites (e.g., Runtime as a base for multiple components).  
- A shorter sequence might exist if some components are optional or auto-installed.  

This rule is provisional and derived from a single successful trajectory. Further testing is required to confirm strict dependencies or reorderings.
</trajectory_skill>

<trajectory_skill id="CU09-R12">


### Provisional Skill: Preview Installation Prerequisites

**Observed Conditions**  
The trajectory shows that installing `preview_ready` failed due to a "missing_processing_prerequisite" after installing `glyph`, `font`, and `text`. The starting stock included `runtime_ready`, but no other components were present initially. The attempt to install `preview` directly after `text` resulted in irreversible failure, indicating a dependency gap.

**Supported Rules**  
- **Dependency Requirement**: Installing `preview` requires prerequisites beyond `runtime_ready`, `glyph`, `font`, and `text`. The failure implies at least one unmet dependency (e.g., `layout`, `raster`, or another component not installed in this sequence).  
- **Single-Use Installation**: Installing a component with missing prerequisites voids the image, as seen when `preview` was attempted without required dependencies.  

**Untested Possibilities**  
- Alternative dependencies (e.g., `layout_ready` or `raster_ready`) might be required for `preview`.  
- Reordering installations (e.g., installing `layout` before `preview`) could resolve the prerequisite issue.  

**Unresolved Cases**  
- The exact prerequisites for `preview` are unspecified in the public context.  
- No evidence confirms whether other components (e.g., `layout`) are required or if `runtime_ready` alone suffices.  

**Preserved Explanations**  
This instance rules out installing `preview` without untested dependencies but does not confirm which specific components are required. Future tasks should prioritize identifying and installing prerequisites before attempting `preview`.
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

<trajectory_skill id="CU09-R14">


### Provisional Skill: Print Component Dependency Check

**Observed Conditions**  
- The Print component installation failed with `missing_processing_prerequisite` after installing Glyph, Font, Layout, and Text.  
- Available outputs at failure included `runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, and `text_ready`.  
- No prior installation of `raster_ready` or `export_ready` occurred in this trajectory.  

**Established Rules**  
- Installing Print requires unmet prerequisites not satisfied by the current set of installed components.  
- The failure explicitly rules out the possibility that {Glyph, Font, Layout, Text} alone are sufficient for Print installation.  

**Untested Possibilities**  
- Print may depend on Raster or Export components (not installed here).  
- Alternative dependencies (e.g., `screen_ready` or `preview_ready`) could exist but were not tested.  

**Preserved Alternatives**  
- The exact prerequisite(s) for Print remain unresolved.  
- The failure does not confirm that Raster/Export are required, only that the current configuration is insufficient.  

**Actionable Insight**  
Before installing Print, verify the presence of `raster_ready` or `export_ready` (or other potential dependencies) via inspection. Reordering installations to address missing prerequisites may resolve the failure.
</trajectory_skill>

<trajectory_skill id="CU09-R15">


### Provisional Skill: Raster Installation Sequence

**Supported Rules:**
- To deliver `raster_ready`, installing prior components (`runtime_ready`, `glyph_ready`, `font_ready`, `layout_ready`, `pdf_ready`) in sequence is a viable path. The trajectory shows these installations completed before `install_raster` succeeded.
- Submission via `submit_installation` is valid only when all required outputs (e.g., `raster_ready`) are present in `available_outputs`.

**Applicability:**
- This sequence assumes no explicit dependencies between components (as none are documented in tool descriptions). The order here may reflect resource allocation or implicit prerequisites not stated in the rules.
- The trajectory confirms that installing `raster` after other components did not trigger an irreversible failure, and submission succeeded.

**Unresolved Cases:**
- **Untested Possibility:** Could `raster_ready` be achieved by skipping some prior installations (e.g., `pdf_ready` or `layout_ready`)? The evidence does not rule this out.
- **Evidence-Ruled-Out Case:** Installing `raster` before completing `runtime_ready` or `glyph_ready` would likely fail, as the trajectory shows no prior attempt to install `raster` without these prerequisites.

**Alternative Explanations:**
- The order of installations may reflect a strategy to minimize work unit expenditure (e.g., installing lightweight components first). No dependency graph is enforced by the rules, so reordering might be permissible in other cases.
</trajectory_skill>

<trajectory_skill id="CU09-R16">


### Provisional Skill: Raster Installation Prerequisite Dependency

**Supported Rules:**
- Installing `raster_ready` requires a missing prerequisite not present in the starting stock (`runtime_ready` alone is insufficient).
- Independent components (e.g., `glyph_ready`, `font_ready`) do not satisfy `raster_ready` dependencies.
- Attempting to install `raster_ready` without its prerequisite voids the work image irreversibly.

**Applicability:**
- This rule applies when `raster_ready` is the required output and the starting stock contains only `runtime_ready`.
- The failure in trajectory `CU09-R16` confirms that installing `raster_ready` directly after non-dependent components (e.g., `glyph`, `font`, `layout`) is invalid.

**Unresolved Cases:**
- The exact prerequisite for `raster_ready` is unspecified in the evidence. Possible candidates include untested components like `preview_ready` or `print_ready`, but this remains unresolved.
- Alternative explanations (e.g., `runtime_ready` requiring additional configuration) are preserved due to insufficient data.

**Observations:**
- Steps 1–5 installed non-dependent components (`glyph`, `font`, `text`, `layout`, `screen`) without issue.
- Step 6 failed with `missing_processing_prerequisite`, confirming a dependency gap for `raster_ready`.
</trajectory_skill>

<trajectory_skill id="CU09-R17">


### Provisional Skill: Screen Installation Prerequisites

**Supported Rule**:  
To achieve `screen_ready`, the following components must be installed in sequence:  
1. `runtime_ready`  
2. `glyph_ready`  
3. `font_ready`  
4. `text_ready`  
5. `screen_ready`  

**Observations**:  
- The trajectory successfully installed `screen_ready` only after installing `runtime`, `glyph`, `font`, and `text` in that order.  
- Each installation step added the corresponding output to `available_outputs`, confirming no intermediate failures.  
- The work order ended with `submit_installation` after all required outputs were ready.  

**Unresolved Cases**:  
- **Untested Possibilities**:  
  - Could `screen_ready` be achieved with fewer prerequisites (e.g., skipping `glyph` or `text`)?  
  - Could the order of installations be rearranged (e.g., `font` before `glyph`)?  
- **Evidence-Ruled-Out Cases**:  
  - Installing `screen` without `runtime`, `glyph`, `font`, or `text` would have voided the image (as per the rule that missing prerequisites void the order).  

**Alternative Explanations**:  
- The dependency chain might reflect supplier-specific constraints rather than universal rules.  
- Other paths (e.g., installing `runtime` and `screen` directly) might exist but were not tested in this instance.  

**Applicability**:  
This sequence applies to this specific work order (`CU09-R17`) where `screen_ready` was the target. Generalization to other tasks requires further testing.
</trajectory_skill>

<trajectory_skill id="CU09-R18">


### Provisional Skill: Screen Installation Prerequisites

**Supported Rules:**
- **Screen installation requires unmet prerequisites** beyond the presence of `font_ready`, `glyph_ready`, and `runtime_ready`. The attempt to install `screen_ready` failed with a "missing_processing_prerequisite" error, even after installing `font` and `glyph`, indicating additional dependencies not yet addressed.

**Applicability:**
- **Observed:** Installing `screen` after `font` and `glyph` (with `runtime` already present) resulted in irreversible failure. This rules out the hypothesis that `font`, `glyph`, and `runtime` alone are sufficient for `screen`.
- **Unresolved:** No explicit dependencies are documented in the tool descriptions. The missing prerequisite could involve another component (e.g., `layout`, `preview`, or `export`) or an installation order constraint not yet tested.

**Alternative Explanations:**
- The failure might stem from an untested dependency (e.g., `layout_ready` or `export_ready`) or an unobserved resource constraint (e.g., insufficient work units or base worksheets). Further evidence is needed to distinguish these possibilities. 

**Actionable Insight:**
- Future tasks requiring `screen_ready` should first verify the presence of all potential prerequisites, including components not explicitly named in the starting stock or installation steps.
</trajectory_skill>

<trajectory_skill id="CU09-R19">


### Provisional Skill: Text Installation Prerequisites

**Observed Rule**:  
To achieve `text_ready`, the trajectory required installing `runtime_ready`, `glyph_ready`, and `font_ready` prior to installing `text_ready`. The sequence `install_runtime → install_glyph → install_font → install_text` succeeded, suggesting these components may be interdependent prerequisites for Text.

**Applicability**:  
This pattern applies when `text_ready` is the target output and the starting image has no pre-installed components. The observed steps indicate that installing `text_ready` directly without its dependencies (Runtime, Glyph, Font) would fail, as the trajectory only succeeded after installing these components in order.

**Unresolved Cases**:  
- **Untested Possibilities**:  
  - Could `text_ready` be installed without `glyph_ready` or `font_ready`?  
  - Might a different order (e.g., `install_font → install_runtime → install_glyph → install_text`) also work?  
  - Are Runtime, Glyph, and Font strictly required, or are some optional?  

- **Evidence-Ruled-Out Cases**:  
  - Installing `text_ready` without first installing `runtime_ready`, `glyph_ready`, and `font_ready` would void the image (as per the trajectory’s irreversible failure rule). The observed success only occurred after these components were installed, implying they are prerequisites.  

**Alternative Explanations**:  
The observed sequence may reflect a specific dependency chain (e.g., Runtime enabling Glyph/Font, which then enable Text), but this is not explicitly documented in the tool definitions. Other trajectories might reveal different dependencies or confirm this pattern.  

**Preserved Inputs/Operations**:  
- Reuse of `runtime_ready`, `glyph_ready`, `font_ready` as prerequisites.  
- Submission only after all required outputs (`text_ready`) are confirmed.  
- Avoidance of redundant installations (e.g., no reinstallation of already-ready components).  

This skill is provisional and context-specific to the observed trajectory.
</trajectory_skill>

<trajectory_skill id="CU09-R20">


### Provisional Skill: Text Installation Prerequisites

**Supported Rules:**  
1. **Text Installation Dependency Chain**: To achieve `text_ready`, install `glyph_ready` → `font_ready` → `text_ready` in sequence. Each step produces a required output for the next.  
2. **Prerequisite Validation**: Installing a component with unmet dependencies (e.g., `install_raster` without required prerequisites) voids the image and ends the order.  

**Applicability:**  
- The trajectory confirms that `glyph`, `font`, and `text` installations are valid and sequential for `text_ready`.  
- The failure at `install_raster` demonstrates that attempting to install components with unresolved dependencies is invalid.  

**Unresolved Cases:**  
- The exact prerequisites for `raster_ready` are unspecified in the context. While the evidence rules out installing `raster` without dependencies, alternative explanations (e.g., missing `layout_ready` or `runtime_ready` as prerequisites) remain untested.  

**Preserved Alternatives:**  
- Independent installations (e.g., `install_export` or `install_print`) may be valid if their prerequisites are met, but they are unrelated to the `text_ready` goal.  

**Observations:**  
- The steps `install_glyph` → `install_font` → `install_text` succeeded, confirming the dependency chain.  
- The `install_raster` attempt failed due to a missing prerequisite, which was not required for the `text_ready` target.
</trajectory_skill>