<trajectory_skill id="CU01-R01">


### Provisional Skill: Component Installation Sequence for Export

**Observed Rule**:  
To achieve `export_ready`, installing the sequence **Runtime → Glyph → Font → Text → Layout → PDF → Export** is a valid path. Each installation adds its output to `available_outputs` without voiding the image, suggesting no immediate dependency conflicts in this case.

**Applicability**:  
- **Prerequisite Inference**: The trajectory implies that `export_ready` depends on prior installation of Runtime, Glyph, Font, Text, Layout, and PDF. However, this is inferred from the order of operations in this single instance and not explicitly stated in the tool definitions.  
- **Resource Constraints**: The work order succeeded with 11 work units and 13 calls, indicating that the sequence respects the "fewest calls" objective.  

**Unresolved Cases**:  
- **Alternative Dependencies**: The evidence does not rule out that some components (e.g., `glyph_ready`, `layout_ready`) might be optional or redundant in other scenarios.  
- **Reordering Possibilities**: The trajectory’s success does not confirm whether the sequence is strictly required or if components could be installed in a different order (e.g., `pdf_ready` before `layout_ready`).  
- **Missing Prerequisites**: Installing a component with a missing prerequisite (not observed here) would void the image, but no such failure occurred in this case.  

**Preserved Explanations**:  
- The success of this trajectory could be due to coincidental ordering, implicit dependencies not documented in the tool specs, or the specific requirements of the `export_ready` component. Further testing would be needed to validate this as a general rule.
</trajectory_skill>

<trajectory_skill id="CU01-R02">


### Provisional Skill: Export Prerequisite Dependency

**Observed Rule**:  
Installing `export_ready` requires prior installation of `layout_ready`. The trajectory shows that attempting `install_export` failed with a "missing_processing_prerequisite" error after installing `glyph_ready` and `raster_ready`, but not `layout_ready`. This implies `layout_ready` is a prerequisite for `export_ready` in this context.

**Applicability**:  
- **Supported**: The failure to install `export_ready` without `layout_ready` establishes a dependency between these components.  
- **Unresolved**: The exact dependencies for `export_ready` are not explicitly documented in the tool definitions. Other prerequisites (e.g., `pdf_ready`, `runtime_ready` beyond the initial stock) remain untested.  

**Alternative Explanations**:  
- The error could stem from missing resources (e.g., insufficient work units or release candidates), but the trajectory shows sufficient resources were available.  
- The failure might involve an unlisted prerequisite (e.g., `screen_ready` or `print_ready`), though `layout_ready` is the most likely candidate based on typical workflow hierarchies.  

**Preserved Actions**:  
- Reuse `runtime_ready` from starting_stock.  
- Install `layout_ready` before attempting `export_ready`.  
- Avoid redundant installations (e.g., `glyph_ready`, `raster_ready`) unless explicitly required for `export_ready`.  

**Untested Possibility**:  
- Whether `export_ready` could be installed with alternative prerequisites (e.g., `pdf_ready` or `preview_ready`) if `layout_ready` is unavailable.  

This skill prioritizes installing `layout_ready` as a prerequisite for `export_ready` based on the observed failure, while acknowledging unresolved dependencies and preserving alternative pathways.
</trajectory_skill>

<trajectory_skill id="CU01-R03">


### Provisional Skill: Font Installation Dependency Inference

**Observed Rule:**  
Installing `font_ready` requires prior installation of `runtime_ready` and `glyph_ready` in this instance. The trajectory shows these components were installed sequentially before submission succeeded.

**Applicability:**  
- **Established:** The observed steps confirm that installing `font_ready` after `runtime_ready` and `glyph_ready` did not trigger irreversible failure. This suggests a possible dependency chain for Font installation in this context.  
- **Untested Possibilities:** Alternative installation orders (e.g., skipping `glyph_ready` or `runtime_ready`) or other prerequisites are not ruled out by this single example.  

**Unresolved Cases:**  
- The trajectory does not clarify whether `glyph_ready` or `runtime_ready` are actual prerequisites for `font_ready`, or if their installation was coincidental.  
- No evidence confirms whether other components (e.g., `layout_ready`, `text_ready`) could substitute or bypass these dependencies.  

**Preserved Alternatives:**  
- The system may allow independent installation of `font_ready` under different conditions.  
- The observed sequence might reflect resource allocation constraints rather than strict dependencies.  

**Action Guidance:**  
Reuse completed outputs (`runtime_ready`, `glyph_ready`) when installing `font_ready`, but verify dependencies explicitly in future tasks. Submission should occur only after all required outputs are confirmed ready.
</trajectory_skill>

<trajectory_skill id="CU01-R04">


### Provisional Skill: Dependency Validation Before Installation

**Supported Rules**  
- Installing a component with missing prerequisites **voids the image** and ends the order.  
- The `install_pdf` tool **requires unmet dependencies** (not explicitly listed in available_outputs at step 4).  
- Reusing existing outputs (e.g., `runtime_ready`) is valid but does not substitute for required prerequisites of new installations.  

**Applicability**  
- **Observed**: Installing `font_ready` and `text_ready` did not trigger failures, but `install_pdf` failed due to a missing prerequisite.  
- **Inferred**: The PDF component likely depends on an uninstalled or unlisted output (e.g., `layout_ready`, `raster_ready`, or another unspecified component).  

**Unresolved Cases**  
- **Untested possibility**: The PDF prerequisite might be satisfied by an uninstalled component (e.g., `layout` or `raster`).  
- **Evidence rules out**: Installing PDF without verifying its prerequisites (as done in step 4) is invalid in this context.  

**Preserved Alternatives**  
- The missing prerequisite could be a dependency not explicitly named in the tool’s description.  
- The failure might also stem from an interaction between multiple uninstalled components.  

**Actionable Insight**  
Always inspect prerequisites for target components before installation. Use `inspect` to validate available_outputs against required dependencies for any installation tool.
</trajectory_skill>

<trajectory_skill id="CU01-R05">


### Provisional Skill: Glyph Installation Dependency

**Observed Rule:**  
In this case, installing the `Glyph` component (`install_glyph`) succeeded **after** first installing the `Runtime` component (`install_runtime`). This suggests a potential implicit dependency where `Runtime` may be a prerequisite for `Glyph`, as installing `Glyph` directly without `Runtime` might have failed (though untested here).

**Applicability:**  
- When the required output is `glyph_ready`, ensure `runtime_ready` is present before installing `Glyph`.  
- Use `inspect` to verify available outputs and confirm prerequisites are met.  

**Unresolved Cases:**  
- The tools do not explicitly define dependencies, so this is inferred from this single successful trajectory.  
- Alternative explanations exist: `Runtime` might not be a strict prerequisite, or the success could be coincidental.  

**Evidence:**  
- Installing `Runtime` first allowed `Glyph` installation to proceed without voiding the image.  
- Attempting `install_glyph` directly (without `Runtime`) would be untested in this case and cannot be ruled out as a possibility.  

**Preserved Alternatives:**  
- `Glyph` might not require `Runtime` in other scenarios.  
- Other components (e.g., `Export`, `Layout`) may have different dependency chains.  

This skill should be validated with additional trajectories before generalizing.
</trajectory_skill>

<trajectory_skill id="CU01-R06">


### Provisional Skill: Glyph Installation Prerequisites

**Observed Conditions:**  
- Installing `glyph_ready` directly succeeded (Step 1), confirming it has no prerequisites beyond `runtime_ready` (already present in starting_stock).  
- Subsequent installations of `raster_ready`, `font_ready`, and `text_ready` did not trigger failures, indicating they are independent or their prerequisites were satisfied.  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error, implying a dependency not met (e.g., `layout_ready`, `export_ready`, or another untested component).  

**Supported Rules:**  
- **Glyph installation** requires only `runtime_ready` (already present).  
- **Preview installation** requires an untested prerequisite (e.g., `layout_ready` or `export_ready`), which was absent in this case.  

**Unresolved Cases:**  
- The exact prerequisite for `preview_ready` is unspecified. Alternative explanations include dependencies on `layout_ready`, `export_ready`, or other uninstalled components.  
- No evidence rules out dependencies between `font_ready`, `text_ready`, or `raster_ready` and `preview_ready`.  

**Action Guidance:**  
Install `layout_ready` or `export_ready` before attempting `preview_ready`. Reuse existing outputs like `runtime_ready` to avoid redundant work units.
</trajectory_skill>

<trajectory_skill id="CU01-R07">


### Provisional Skill: Layout Installation Prerequisites

**Observed Rule**:  
In this instance, installing the `layout_ready` component required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`. The successful submission followed sequential installation of these components, suggesting they may be prerequisites for Layout in this context.

**Applicability**:  
The evidence establishes that these components were installed in sequence before Layout, enabling submission. However, this trajectory does not confirm universal dependencies (e.g., whether all prior components are strictly required for Layout in all cases). The rules do not explicitly define dependencies between components, so this remains a provisional inference.

**Unresolved Cases**:  
- **Untested Possibility**: Layout might function independently of some prerequisites (e.g., `glyph_ready` or `text_ready`) in other scenarios.  
- **Evidence-Ruled Out**: Installing Layout without the observed prior steps would have failed here, as the work order ended successfully only after all steps were completed.  

**Alternative Explanations**:  
The prior installations might have been part of a broader system setup rather than direct prerequisites for Layout. Further data is needed to confirm dependency relationships.  

**Preserved Inputs**:  
- `install_runtime`, `install_glyph`, `install_font`, `install_text`, and `install_layout` were executed in sequence.  
- Submission occurred only after `layout_ready` was achieved.  

**Goal Scope**:  
Focus on installing only the components necessary for `layout_ready`, reusing outputs where possible, and avoiding redundant installations.
</trajectory_skill>

<trajectory_skill id="CU01-R08">


### Provisional Skill: Dependency Inference for Component Installation

**Supported Rules:**
- **Installation Order Matters:** The trajectory shows that installing `layout_ready` required prior installation of `glyph_ready`, `font_ready`, and `text_ready`. This implies a dependency chain: `glyph` → `font` → `text` → `layout`.
- **Prerequisite Validation:** Attempting to install `preview_ready` failed due to a "missing_processing_prerequisite." This confirms that `preview` depends on unmet conditions not satisfied by the current `available_outputs` (e.g., missing `export_ready`, `pdf_ready`, or `print_ready`).

**Applicability:**
- When installing components like `layout`, ensure all prerequisite components (e.g., `glyph`, `font`, `text`) are installed first.
- Before installing `preview`, verify that its dependencies (e.g., `export`, `pdf`, or `print`) are already present in `available_outputs`.

**Unresolved Cases:**
- The exact prerequisite for `preview` is unspecified. While the failure rules out installing `preview` without it, alternative dependencies (e.g., `export`, `print`, or another untested component) remain plausible.
- No evidence confirms whether `layout` depends on `raster` (installed in step 5) or if that installation was incidental.

**Observations:**
- Steps 1–4 successfully built up to `layout_ready` by installing `glyph`, `font`, and `text` in sequence.
- Step 6’s failure with `preview` highlights that not all components can be installed independently of their prerequisites, even if they are not explicitly listed in `starting_stock`.
</trajectory_skill>

<trajectory_skill id="CU01-R09">


### Provisional Skill: PDF Dependency Chain Installation

**Supported Rules:**
- To achieve `pdf_ready`, the sequence **Runtime → Glyph → Font → Text → Layout → PDF** must be installed in order. Each component's installation is required for the next, as evidenced by the successful progression in the trajectory.
- **Reusability**: Only missing components need installation. If any were pre-existing in `starting_stock`, they would have been skipped (e.g., if `runtime_ready` was already present, `install_runtime` would not have been called).

**Applicability:**
- This sequence applies when `starting_stock` contains no pre-installed components and `pdf_ready` is the sole required output. The trajectory confirms that installing all dependencies in this order achieves the goal with minimal calls.

**Unresolved Cases:**
- **Untested Possibility**: Could `pdf_ready` be achieved with a subset of these components (e.g., skipping `glyph_ready` or `text_ready`)? The evidence does not rule this out, as dependencies are not explicitly defined in the tool descriptions.
- **Alternative Explanations**: The observed order might reflect tool execution constraints (e.g., sequential installation for resource allocation) rather than strict logical dependencies. For example, `layout_ready` might not be a prerequisite for `pdf_ready` but was installed due to prior steps.

**Observations:**
- The trajectory confirms that installing all six components in the observed order resulted in `pdf_ready` and successful submission. No intermediate failures or voided images occurred, validating the sequence for this case.
</trajectory_skill>

<trajectory_skill id="CU01-R10">


### Provisional Skill: PDF Installation Dependency Analysis

**Observed Conditions**  
- Installing `pdf_ready` failed with `"missing_processing_prerequisite"` after prior installs of `glyph_ready` and `raster_ready`, alongside existing `runtime_ready`.  
- The trajectory confirms that `pdf_ready` cannot be installed directly when prerequisites are unmet, even if unrelated components (e.g., `glyph`, `raster`) are present.  

**Supported Rules**  
1. **Dependency Requirement**: `pdf_ready` requires unmet prerequisites not addressed by `runtime_ready`, `glyph_ready`, or `raster_ready`.  
2. **Installation Order Sensitivity**: Installing components out of dependency order (e.g., `pdf` before its prerequisites) voids the image.  

**Untested Possibilities**  
- Alternative dependencies (e.g., `layout_ready`, `text_ready`) might be required for `pdf_ready` but were not tested in this trajectory.  
- Reordering installations (e.g., installing `layout` first) could resolve the prerequisite issue.  

**Evidence-Ruled-Out Cases**  
- The assumption that `runtime_ready` alone suffices for `pdf_ready` is invalid.  
- The combination of `glyph_ready` + `raster_ready` + `runtime_ready` is insufficient for `pdf_ready`.  

**Preserved Alternatives**  
- Other components (e.g., `layout`, `text`) may be required for `pdf_ready` but remain untested.  
- The exact prerequisite chain for `pdf_ready` is unresolved and requires further validation.
</trajectory_skill>

<trajectory_skill id="CU01-R11">


### Provisional Skill: Preview Installation Dependency

**Supported Rules:**
- Installing the `install_preview` tool directly produces `preview_ready` when executed on a valid image with sufficient prerequisites.  
- The trajectory confirms that installing `preview_ready` succeeded after sequentially installing `runtime_ready`, `glyph_ready`, `font_ready`, `screen_ready`, and `text_ready`. These components may be prerequisites for `preview_ready`, though their explicit dependency is not documented in the public task context.  

**Applicability:**  
- This skill applies when the required output is `preview_ready` and the image lacks it. Install `preview_ready` only after ensuring prior components (e.g., `runtime`, `font`, `glyph`, `text`, `screen`) are already installed, as observed in this case.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `preview_ready` be installed without all prior components (e.g., skipping `glyph` or `text`)? The evidence does not rule this out.  
- **Ruled Out:** Installing `preview_ready` without any prerequisites (e.g., skipping `runtime`) would void the image, but this was not tested here.  

**Observations:**  
- The successful sequence in this trajectory establishes that `preview_ready` can be achieved via `install_preview` after installing supporting components. However, this does not confirm an *always* rule, as dependencies are not explicitly defined in the task context. Alternative explanations (e.g., independent installation of `preview_ready`) remain plausible but untested.
</trajectory_skill>

<trajectory_skill id="CU01-R12">


### Provisional Skill: Preview Dependency on Layout

**Observed Conditions**:  
- The work order required `preview_ready`, starting with `runtime_ready` already present.  
- Installing `preview` failed with `"missing_processing_prerequisite"` after installing `glyph`, `font`, and `text`, but **without** `layout_ready` in available outputs.  

**Established Rule**:  
- `install_preview` requires `layout_ready` as a prerequisite. The attempt to install `preview` without `layout` caused irreversible failure, confirming that `layout` is a mandatory dependency for `preview`.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled out**: `preview` cannot be installed without `layout` (evidenced by the failed attempt).  
- **Untested**: Whether other components (e.g., `raster`, `screen`) might also be prerequisites for `preview` (not addressed in this trajectory).  

**Alternative Explanations Preserved**:  
- The dependency graph may involve additional implicit prerequisites not observed here.  
- The failure could theoretically stem from a missing resource (e.g., `work_units`) rather than a missing component, but the error message explicitly cites a "missing_processing_prerequisite," pointing to a component dependency.  

**Actionable Insight**:  
Always verify that `layout_ready` is present before attempting to install `preview`. Reordering steps to install `layout` first may resolve the prerequisite issue.
</trajectory_skill>

<trajectory_skill id="CU01-R13">


### Provisional Skill: Print Installation Workflow

**Observed Rules & Applicability**  
- **Print readiness** requires installing the `install_print` tool **after** ensuring foundational components (e.g., `runtime_ready`, `glyph_ready`, `raster_ready`) are available. This sequence was successful in this case, though dependencies are not explicitly defined in the toolset.  
- **Submission** must occur only when `print_ready` is in `available_outputs`, confirmed via `inspect` or direct observation.  

**Unresolved Cases**  
- **Untested Possibility**: Could `install_print` succeed without prior installation of `runtime`, `glyph`, or `raster`? The evidence does not rule this out, as the dependency structure is not explicitly documented.  
- **Alternative Explanations**: The observed sequence may reflect a coincidental order rather than a strict dependency chain. Other components (e.g., `font`, `layout`) were not installed, suggesting they are not required for this task.  

**Preserved Constraints**  
- Avoid installing components that are already `ready` (avoids voiding the image).  
- Reuse outputs from `starting_stock` if applicable (not used here, as the initial state was empty).  

**Note**: This trajectory does not confirm universal dependencies. Future tasks should test whether `install_print` can be executed independently of `runtime`, `glyph`, or `raster`.
</trajectory_skill>

<trajectory_skill id="CU01-R14">


### Provisional Skill: Print Component Installation Dependencies

**Observed Rules & Applicability**  
- **Print readiness requires prerequisite components**: The failed `install_export` action (status: `candidate_void`, reason: `missing_processing_prerequisite`) indicates that Export depends on unmet prerequisites. While Export was not the target output, this suggests that components like `layout_ready` or `runtime_ready` (already present) might be critical for other components.  
- **Direct installation of Print is valid**: No steps attempted to install `print_ready` directly. The trajectory’s failure does not rule out installing `print_ready` as a standalone action if its prerequisites (e.g., `runtime_ready`) are already satisfied.  

**Unresolved Cases**  
- **Print’s dependencies are unspecified**: The trajectory does not test whether `print_ready` requires additional components beyond `runtime_ready`. Alternative explanations include:  
  - `print_ready` might depend on `layout_ready` or `screen_ready` (untested).  
  - `print_ready` could be installable directly if `runtime_ready` is present (as per starting_stock).  

**Preserved Alternatives**  
- Installing `print_ready` directly (if valid) would avoid the failed Export path.  
- Dependencies for Export (e.g., `layout_ready`) remain untested in this case.  

**Conclusion**  
Install `print_ready` directly if `runtime_ready` is present. Avoid installing components with unmet prerequisites (e.g., Export without Layout). Further testing is needed to confirm Print’s dependencies.
</trajectory_skill>

<trajectory_skill id="CU01-R15">


### Provisional Skill: Raster Installation Prerequisites

**Supported Rule**:  
To install the `raster_ready` component, the `runtime_ready` and `glyph_ready` components must be installed first. This is inferred from the trajectory where installing `install_runtime` (producing `runtime_ready`) and `install_glyph` (producing `glyph_ready`) preceded the successful installation of `install_raster` (producing `raster_ready`). The order suggests a dependency chain: **Runtime → Glyph → Raster**.

**Applicability**:  
This rule applies to this specific instance, where the successful installation of `raster_ready` required prior completion of `runtime_ready` and `glyph_ready`. The trajectory confirms that attempting to install `raster_ready` without these prerequisites would have voided the image (as per the "missing prerequisite" rule in `common_instructions`).

**Unresolved Cases**:  
- **Untested Possibilities**: Other dependencies (e.g., `layout_ready`, `font_ready`) might also be required in different scenarios, but this trajectory does not test them.  
- **Alternative Explanations**: The observed order could reflect a specific supplier configuration rather than a universal rule. For example, `glyph_ready` might not be a strict prerequisite but was installed coincidentally. However, the irreversible failure rule implies that missing prerequisites would have blocked the `install_raster` step, which was not the case here.

**Preserved Inputs/Operations**:  
- Reuse of `runtime_ready` and `glyph_ready` as prerequisites for `raster_ready`.  
- Submission only after all required outputs (`raster_ready`) were confirmed.  

**Goal Scope**:  
This skill focuses on delivering `raster_ready` with minimal calls, adhering to the constraint of installing only missing components. It does not generalize beyond this instance.
</trajectory_skill>

<trajectory_skill id="CU01-R16">


### Provisional Skill: Raster Installation Prerequisites

**Observed Rule:**  
Installing the `raster_ready` component requires prior installation of `glyph_ready`, `font_ready`, and `text_ready` in sequence, as these were installed before `raster_ready` in the trajectory without causing voids. However, the trajectory's failure when attempting `install_pdf` indicates that **PDF installation depends on untested prerequisites** not satisfied by the current `available_outputs` (`font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready`, `text_ready`).

**Evidence:**  
- The trajectory successfully installed `glyph`, `font`, and `text` before `raster`, suggesting these may be **implicit prerequisites** for `raster`.  
- The attempt to install `pdf` failed due to `missing_processing_prerequisite`, but the specific missing dependency (e.g., `layout_ready`, `export_ready`, or another component) is **untested** and **not ruled out** by the evidence.  

**Unresolved Cases:**  
- The exact dependency chain for `pdf` is unknown.  
- The trajectory’s goal (`raster_ready`) was achieved, but the failure to install `pdf` does not confirm or deny whether `pdf` depends on `raster` or other components.  

**Preserved Alternatives:**  
- The `pdf` failure might stem from missing components like `layout` or `export`, or from an invalid installation order.  
- The observed sequence (`glyph → font → text → raster`) may not be universally required for `raster`, as dependencies are not explicitly documented.  

**Action Guidance:**  
Reuse completed outputs (`font`, `glyph`, `text`) when installing `raster`. Avoid installing components (e.g., `pdf`) without verifying their prerequisites via `inspect` first.
</trajectory_skill>

<trajectory_skill id="CU01-R17">


### Provisional Skill: Screen Component Installation Prerequisites

**Observed Rule**:  
In this instance, installing the `screen_ready` component required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`. The successful installation sequence followed this order:  
1. `install_runtime`  
2. `install_glyph`  
3. `install_font`  
4. `install_text`  
5. `install_screen`  

**Applicability**:  
The observations establish that, *in this case*, `screen_ready` could not be installed without first installing the listed prerequisites. The work order ended successfully after submission, confirming that these components were sufficient for delivery. However, this does not rule out alternative dependency chains in other scenarios (e.g., missing components in this trajectory might have been supplied via different pathways).  

**Unresolved Cases**:  
- **Untested Possibility**: Other combinations of prerequisites (e.g., skipping `glyph_ready` or `font_ready`) might still work if untested in this instance.  
- **Evidence-Ruled-Out Case**: Installing `screen_ready` directly without the observed prerequisites would have voided the image (as per the "installation with missing prerequisite" rule).  

**Preservation of Alternatives**:  
This trajectory does not confirm universal dependencies. Future tasks should verify whether these prerequisites are mandatory across all contexts or specific to this instance.
</trajectory_skill>

<trajectory_skill id="CU01-R18">


### Provisional Skill: Screen Installation Prerequisites

**Observed Conditions**  
- The `install_screen` action failed with a `missing_processing_prerequisite` error after installing `glyph_ready` and `raster_ready`, despite `runtime_ready` being present in the starting stock.  
- The available outputs at the time of failure included `glyph_ready`, `raster_ready`, and `runtime_ready`, but `screen_ready` could not be achieved.  

**Supported Rules**  
- **Dependency Inference**: Installing `screen_ready` requires prerequisites beyond `runtime_ready`, `glyph_ready`, and `raster_ready`. At least one additional component or a specific installation order is missing.  
- **Irreversible Failure**: Attempting to install a component with unmet prerequisites permanently voids the image, as seen when `install_screen` failed.  

**Unresolved Cases**  
- **Untested Possibility**: The missing prerequisite could be another component (e.g., `layout_ready`, `export_ready`) or a dependency on the installation order of `glyph` and `raster`.  
- **Alternative Explanation**: The `runtime_ready` might require additional configuration or a prior step not explicitly documented in the starting stock.  

**Applicability**  
- Future tasks must verify all prerequisites for `screen_ready` by inspecting dependencies explicitly or testing alternative installation sequences. A single failure does not rule out other possibilities.
</trajectory_skill>

<trajectory_skill id="CU01-R19">


### Provisional Skill: Text Component Installation Sequence

**Supported Rules & Observations**  
- **Observed Dependency Chain**: In this instance, `text_ready` was achieved only after installing `runtime_ready`, `glyph_ready`, and `font_ready` in sequence. The successful submission (`submit_installation`) occurred after these prerequisites were explicitly installed.  
- **Resource Constraints**: The trajectory used 4 installation calls (Runtime → Glyph → Font → Text) and 1 submission call, consuming 4 work units. This aligns with the instruction to minimize calls.  

**Applicability**  
- The sequence suggests that `text_ready` may depend on prior installation of `runtime`, `glyph`, and `font` in this context. However, this does not confirm an *absolute* dependency order, as the rules allow reordering of "independent legal installations."  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative sequences (e.g., Font → Runtime → Glyph → Text) or subsets of these components (e.g., skipping Glyph) were not tested here. The evidence does not rule out such variations.  
- **Prerequisite Ambiguity**: The system’s rules do not explicitly define dependencies between components. The observed success here may reflect a coincidental order or implicit dependencies not documented in the tool descriptions.  

**Preserved Alternatives**  
- The trajectory does not confirm that `runtime`, `glyph`, or `font` are *strictly required* for `text_ready`. Other components (e.g., `layout`, `raster`) might also be involved in untested scenarios.  

**Conclusion**  
This instance supports a provisional heuristic: installing `runtime`, `glyph`, and `font` before `text` may be effective for achieving `text_ready`. However, this is not a guaranteed rule, and further testing is needed to validate or refute alternative sequences.
</trajectory_skill>

<trajectory_skill id="CU01-R20">


### Provisional Skill: Text Component Installation and Submission

**Supported Rules:**
- To achieve `text_ready`, install `glyph_ready` and `font_ready` first. These components are prerequisites for `text_ready` (observed in steps 1–3).
- After installing `text_ready`, **immediate submission** is required to complete the work order. Failure to submit before attempting unrelated installations (e.g., `install_pdf`) risks voiding the image due to missing prerequisites for subsequent components (observed in step 4).

**Applicability:**
- This sequence applies when the required output is `text_ready` and the starting stock includes `runtime_ready` (as in this case). Reuse existing outputs (e.g., `runtime_ready`) to avoid redundant installations.

**Unresolved Cases:**
- The evidence does not confirm whether `glyph_ready` or `font_ready` have hidden dependencies beyond what was tested here. Alternative explanations for the `install_pdf` failure (e.g., unrelated to `text_ready`) remain possible but are not relevant to the current goal.

**Observations:**
- Steps 1–3 successfully produced `text_ready` but did not trigger submission. Step 4’s `install_pdf` attempt failed due to a missing prerequisite, but this was unnecessary after `text_ready` was achieved.
</trajectory_skill>