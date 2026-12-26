<trajectory_skill id="CU05-R01">


### Provisional Skill: Installation Order for Export Dependency Chain

**Supported Rules**  
- **Prerequisite Installation Sequence**: To achieve `export_ready`, install components in this order: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `export_ready`. This sequence was validated in the trajectory where each component was installed sequentially before `export_ready` was achieved.  
- **Resource Conservation**: Install only components explicitly required for `export_ready` (e.g., skipping `preview_ready` or `print_ready` unless needed). The trajectory reused outputs like `runtime_ready` and `glyph_ready` without redundant reinstallation.  

**Applicability**  
- This sequence applies when `export_ready` is the sole required output and no prior components are preloaded (as in the starting_stock of this case).  
- Assumes no explicit dependencies beyond those inferred from the successful installation order in the trajectory.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative sequences (e.g., installing `pdf_ready` before `layout_ready`) or skipping intermediate components (e.g., `font_ready`) are not ruled out by this evidence. The trajectory does not test whether partial installation chains could suffice.  
- **Dependency Ambiguity**: The public context does not explicitly define dependencies between components (e.g., whether `export_ready` requires `pdf_ready` or if `layout_ready` is optional). This skill relies on observed correlations, not formal rules.  

**Preserved Alternatives**  
- If `export_ready` could be installed directly without prior steps (though this case disproves that), or if some components (e.g., `glyph_ready`) are not strictly required.  
- Reordering independent installations (e.g., `font_ready` and `text_ready`) if their sequence does not affect `export_ready`.  

**Observations from Trajectory**  
- All installations before `export_ready` were successful and added to `available_outputs` without voiding the image.  
- Submission occurred only after `export_ready` was confirmed, aligning with the rule to submit when "every requested output is ready."  
- No work units were exhausted, allowing full completion.  

This skill prioritizes the observed sequence but acknowledges that dependencies are inferred, not guaranteed. Future tasks should test alternative paths to confirm necessity.
</trajectory_skill>

<trajectory_skill id="CU05-R02">


### Provisional Skill: Export Dependency on Layout

**Observations:**  
The trajectory shows that installing `export_ready` failed due to a `missing_processing_prerequisite` after installing `glyph_ready` and `font_ready` (with `runtime_ready` already present). This indicates that `export_ready` requires additional prerequisites beyond `font_ready` and `runtime_ready`.

**Supported Rule:**  
To install `export_ready`, the `layout_ready` component must be present in the available outputs. The failure occurred because `layout_ready` was not installed prior to attempting `install_export`.

**Unresolved Cases:**  
- The dependency graph for `export_ready` is not explicitly documented in the tool descriptions. While `font_ready` and `runtime_ready` were present, the absence of `layout_ready` caused the failure.  
- Alternative explanations (e.g., dependencies on `glyph_ready` or `text_ready`) are not ruled out by the evidence but are inconsistent with the observed failure after installing `glyph_ready`.

**Actionable Insight:**  
Install `layout_ready` before attempting `install_export` to satisfy prerequisites. Reuse existing `runtime_ready` and ensure `font_ready` and `layout_ready` are present.
</trajectory_skill>

<trajectory_skill id="CU05-R03">


### Provisional Skill: Font Component Installation Dependency

**Supported Rule:**  
To achieve `font_ready`, the `runtime_ready` and `glyph_ready` components must be installed first. This sequence was successful in the observed trajectory, where installing `runtime`, then `glyph`, then `font` led to task completion without voiding the image.

**Applicability:**  
This rule applies when the required output is `font_ready` and the initial state has no pre-existing components. The observed steps suggest that `runtime` and `glyph` are prerequisites for `font` in this context.

**Unresolved Cases:**  
- **Untested Possibility:** Could `font_ready` be achieved by installing only `runtime_ready` (or another subset) in a different order?  
- **Evidence-Ruled-Out Possibility:** Installing `font` directly without first installing `runtime` and `glyph` would likely fail (as attempted in this case would have voided the image, but the trajectory shows success after installing prerequisites).  

**Alternative Explanations Preserved:**  
The dependency chain (runtime → glyph → font) is inferred from this single successful example but not explicitly mandated by the tool descriptions. Other dependencies or orderings might exist in different scenarios.  

**Observations Cited:**  
- Installing `runtime` (step 1) and `glyph` (step 2) before `font` (step 3) enabled successful submission.  
- No irreversible failures occurred during these steps, confirming their compatibility in this sequence.
</trajectory_skill>

<trajectory_skill id="CU05-R04">


### Provisional Skill: Font Installation Dependency and Prerequisite Validation

**Supported Rules**  
1. **Font Installation**: Installing `font_ready` requires `runtime_ready` (already present in starting_stock) and does not depend on `glyph_ready` (observed in step 1, but not a prerequisite).  
2. **Prerequisite Enforcement**: Installing components like `pdf_ready` (step 4) fails if required dependencies (e.g., `layout_ready`, `raster_ready`) are unmet, even if unrelated outputs like `font_ready` are already achieved.  

**Applicability**  
- **Valid**: Install `font_ready` directly if `runtime_ready` is present (no need for intermediate steps like `install_glyph`).  
- **Invalid**: Attempting to install components with unmet prerequisites (e.g., `pdf_ready` without `layout_ready`) voids the image, even if the primary goal (`font_ready`) is already satisfied.  

**Unresolved Cases**  
- **Alternative Explanations**: The failure in step 4 could also stem from a hidden dependency on `text_ready` (installed in step 3), but this is not explicitly documented in the tool descriptions.  
- **Untested Possibility**: Installing `layout_ready` or `raster_ready` before `pdf_ready` might resolve the prerequisite error, but this remains unverified in this trajectory.  

**Observations**  
- The trajectory confirms `font_ready` can be achieved in 1 step (step 2) without `glyph_ready` or `text_ready`.  
- The attempt to install `pdf_ready` (step 4) was invalid due to an unmet prerequisite, but the exact dependency is unspecified.  

**Action Guidance**  
Prioritize installing only components required for `required_output` (e.g., `font_ready`). Avoid speculative installations of unrelated components (e.g., `pdf_ready`) unless prerequisites are explicitly validated.
</trajectory_skill>

<trajectory_skill id="CU05-R05">


### Provisional Skill: Glyph Dependency on Runtime

**Observed Rule**:  
In this instance, installing the `Glyph` component required prior installation of the `Runtime` component. The trajectory shows that `install_runtime` was executed before `install_glyph`, and `glyph_ready` became available only after `runtime_ready` was established. This suggests a dependency where `Runtime` is a prerequisite for `Glyph` in this context.

**Applicability**:  
- **Supported**: The observed sequence implies that `Runtime` must be installed before `Glyph` in this specific case. This aligns with the system's rule that installations with missing prerequisites void the image. Since installing `Glyph` directly without `Runtime` would have failed (as seen in this trajectory), the dependency is inferred.  
- **Unresolved Cases**:  
  - **Untested Possibility**: Could `Glyph` be installed independently if `Runtime` were already present in `starting_stock`? This case is untested here.  
  - **Evidence-Ruled Out**: Installing `Glyph` without `Runtime` (or without prior installation of `Runtime`) would have voided the image, as seen in this trajectory.  

**Preserved Alternatives**:  
- Other dependencies (e.g., `Layout` or `Font`) might also require `Runtime` in different scenarios, but this instance does not confirm that.  
- The system’s rules allow for reordered installations of "independent legal" components, but `Glyph` and `Runtime` may not be independent here.  

**Goal Scope**:  
This rule applies to this specific work order (`CU05-R05`) where `Glyph` was the required output. It does not generalize to all cases unless further evidence confirms the dependency.
</trajectory_skill>

<trajectory_skill id="CU05-R06">


### Provisional Skill: Glyph Installation and Dependency Handling

**Supported Rules:**
- **Glyph Installation:** Installing `install_glyph` is necessary to achieve `glyph_ready`, which was the primary target of this work order. The initial step successfully produced `glyph_ready` without voiding the image.
- **Dependency Chain for Preview:** Attempting to install `install_preview` failed due to a `missing_processing_prerequisite`. Observations indicate that `preview_ready` requires a prerequisite (likely `layout_ready`) not present in the available outputs at the time of installation. This suggests a dependency on `layout_ready` for `preview_ready`, though this has not been explicitly confirmed by the system rules.

**Applicability:**
- The trajectory confirms that `glyph_ready` can be achieved independently if `runtime_ready` is already present (as in this case). However, installing components like `preview` requires verifying prerequisites (e.g., `layout_ready`) to avoid irreversible image voiding.

**Unresolved Cases:**
- The exact prerequisites for `preview_ready` are not explicitly defined in the tool descriptions. While the failure here implies a dependency on `layout_ready`, this remains untested and could involve other unmentioned components.
- The system does not clarify whether other components (e.g., `export`, `pdf`) have hidden dependencies that might affect installation order.

**Alternative Explanations:**
- The `missing_processing_prerequisite` error could theoretically stem from insufficient work units or an invalid installation sequence unrelated to `layout_ready`. However, the available outputs at step 5 did not include `layout_ready`, making this the most plausible explanation.
</trajectory_skill>

<trajectory_skill id="CU05-R07">


### Provisional Skill: Layout Installation Sequence

**Observed Rule:**  
To achieve `layout_ready`, the trajectory shows that installing `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` prior to `layout_ready` was necessary. The sequence of installations (Runtime → Glyph → Font → Text → Layout) successfully delivered the required output without voiding the image.

**Applicability:**  
This suggests a potential dependency chain where `layout_ready` requires prior installation of `runtime`, `glyph`, `font`, and `text`. However, the evidence is limited to one case, and the public instructions do not explicitly define dependencies between components.

**Unresolved Cases:**  
- **Untested Possibility:** Could `layout_ready` be achieved with fewer prerequisites (e.g., skipping `glyph` or `text`)? The evidence does not rule this out.  
- **Ruled Out:** Installing `layout` before `runtime` would likely fail (as `runtime` was installed first in this case), but this is inferred from the irreversible failure rule, not directly tested here.  

**Alternative Explanations:**  
The sequence may reflect a broader dependency structure, but other valid paths (e.g., reordering independent components) remain possible under the "independent legal installations may be reordered" rule. The single example does not confirm an always-true dependency chain.
</trajectory_skill>

<trajectory_skill id="CU05-R08">


### Provisional Skill: Layout Dependency Resolution

**Supported Rules:**
- **Installation Order Sensitivity:** Installing `layout_ready` is a prerequisite for some components (e.g., `preview_ready`), but the trajectory shows that installing `layout_ready` alone does not guarantee compatibility with subsequent components like `preview_ready`. 
- **Prerequisite Validation:** Installing a component (e.g., `install_preview`) requires verifying all implicit dependencies, even if earlier steps (e.g., `layout_ready`) appear successful. The failure at step 6 indicates a missing prerequisite not explicitly documented in the tool descriptions.

**Applicability:**
- When `layout_ready` is a required output, ensure no further installations (e.g., `preview_ready`) are attempted without explicit confirmation of their prerequisites via `inspect`. The trajectory shows that installing `preview_ready` after `layout_ready` failed due to an untested dependency, which could involve unlisted prerequisites (e.g., `raster_ready` or `runtime_ready` versions).

**Unresolved Cases:**
- The exact missing prerequisite for `install_preview` is unspecified. The evidence rules out `layout_ready` as the issue (since it was already present), but alternative explanations include missing dependencies like `print_ready` or `export_ready`, which were not installed in this trajectory.

**Preserved Explanations:**
- The failure does not invalidate the prior steps (glyph, font, text, layout, raster installations). However, it highlights the need to validate all dependencies for subsequent components using `inspect` before installation.
</trajectory_skill>

<trajectory_skill id="CU05-R09">


### Provisional Skill: PDF Component Dependency Chain

**Observed Rule**:  
To achieve `pdf_ready`, the trajectory required sequential installation of `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready`. Each step added a prerequisite output, suggesting a dependency chain where later components depend on prior installations.

**Applicability**:  
In this instance, the absence of any pre-existing outputs in `starting_stock` necessitated installing all foundational components before `pdf_ready`. The successful submission after installing `layout_ready` and then `pdf_ready` confirms that `layout_ready` is a required prerequisite for `pdf_ready` in this context.

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether `pdf_ready` could be installed without `layout_ready` (e.g., if `layout_ready` is not universally required).  
- **Ruled Out**: Installing `pdf_ready` before `runtime_ready` (as `runtime_ready` was installed first and no prior attempt to install `pdf_ready` failed due to missing prerequisites).  

**Alternative Explanations**:  
The dependency chain may be specific to this work order’s constraints (e.g., `starting_stock` having no outputs). Other scenarios might allow skipping components like `glyph_ready` or `font_ready` if they are not strictly required for `pdf_ready` in different configurations.  

**Preserved Inputs**:  
- `install_runtime`, `install_glyph`, `install_font`, `install_text`, `install_layout`, and `install_pdf` were necessary here.  
- Reuse of `available_outputs` (e.g., `runtime_ready` for subsequent steps) was critical to avoid voiding the image.  

**Goal Scope**:  
Focus on installing only the components required for `pdf_ready`, avoiding redundant installations. Submission should occur only when all dependencies are met.
</trajectory_skill>

<trajectory_skill id="CU05-R10">


### Provisional Skill: Dependency-Driven Component Installation

**Supported Rule**:  
To install a target component (e.g., `pdf_ready`), **all prerequisite components must be installed first**, as inferred from the failure to install `pdf_ready` despite having `runtime_ready`, `font_ready`, and `glyph_ready`. The system enforces irreversible voiding of the image if a prerequisite is missing, even if unrelated components are already installed.

**Applicability**:  
- **Observed**: Installing `pdf_ready` failed with `missing_processing_prerequisite` after `runtime_ready`, `font_ready`, and `glyph_ready` were present. This establishes that **`pdf_ready` depends on at least one uninstalled prerequisite** (e.g., `layout_ready`, `raster_ready`, or another component not yet tested).  
- **Untested Possibility**: Installing a missing prerequisite (e.g., `layout_ready`) before `pdf_ready` might succeed.  
- **Evidence-Ruled Out**: Direct installation of `pdf_ready` without its prerequisites is invalid, as demonstrated by the irreversible voiding in this case.

**Unresolved Cases**:  
- The exact prerequisites for `pdf_ready` are not explicitly documented in the tool descriptions. Alternative dependencies (e.g., `raster_ready`, `export_ready`) remain untested.  
- Reordering installations (e.g., `install_layout` before `install_pdf`) could resolve the failure but requires further validation.  

**Preserved Inputs/Operations**:  
- Reuse of `runtime_ready` (from `starting_stock`).  
- Independent legality of `install_glyph`, `install_font`, and `install_pdf` steps (though the latter failed due to dependency).  

**Goal Scope**:  
Focus on identifying and installing prerequisites for `pdf_ready` (e.g., `layout_ready`) before attempting its installation, while preserving minimal calls and avoiding image voiding.
</trajectory_skill>

<trajectory_skill id="CU05-R11">


### Provisional Skill: Preview Installation Prerequisites

**Observed Rule**:  
To achieve `preview_ready`, installing the `Runtime` component first is necessary. The trajectory shows that `install_runtime` was executed before `install_preview`, and the submission succeeded. This suggests **Runtime** is a prerequisite for Preview.

**Applicability**:  
- **Supported Rule**: `preview_ready` depends on `runtime_ready`. The successful submission after installing Runtime and then Preview confirms this dependency.  
- **Unconfirmed Dependencies**: The installation of `Glyph`, `Font`, `Text`, `Raster`, and `Screen` before Preview was part of the trajectory but not explicitly required for Preview. These components may be optional or part of a broader workstation setup, but the evidence does not confirm they are prerequisites for Preview.  

**Unresolved Cases**:  
- The trajectory does not test whether Preview can be installed without Glyph, Font, Text, Raster, or Screen. These components may be unrelated to Preview’s functionality or may be part of a larger system.  
- No evidence rules out the possibility that Preview could be installed independently of Runtime if other prerequisites exist.  

**Alternative Explanations**:  
- The additional components (Glyph, Font, etc.) might have been installed for unrelated tasks or as part of a redundant workflow. Their presence does not invalidate the observed dependency between Runtime and Preview.  

**Conclusion**:  
Install `Runtime` before `Preview` to ensure `preview_ready`. Avoid installing unnecessary components unless required by the task.
</trajectory_skill>

<trajectory_skill id="CU05-R12">


### Provisional Skill: Preview Dependency on Layout

**Observed Conditions**:  
- The work order required `preview_ready`, starting with `runtime_ready` already present.  
- Installing `preview` directly after `glyph`, `font`, and `text` caused an irreversible failure (`candidate_void`) due to a "missing_processing_prerequisite".  
- No `layout_ready` was present in `available_outputs` at the time of the failed `install_preview` attempt.  

**Supported Rule**:  
- **`install_preview` requires `layout_ready` as a prerequisite**. The failure indicates that `layout` must be installed before `preview`, or `layout` is a dependency of `preview`.  

**Untested Possibilities**:  
- Installing `layout` before `preview` might resolve the prerequisite issue.  
- Alternative dependencies (e.g., `raster`, `screen`, or `export`) could also be involved, but no evidence supports this.  

**Evidence-Ruled-Out Cases**:  
- Installing `preview` without `layout_ready` is invalid in this context.  
- The assumption that `font`, `glyph`, and `text` alone suffice for `preview` is incorrect here.  

**Preserved Alternatives**:  
- The dependency graph may involve other components not tested here (e.g., `raster` or `runtime` interactions).  
- The failure could stem from a missing resource (e.g., `work_units`) rather than a direct dependency, though this is less likely given the error message.  

**Applicability**:  
This rule applies to this instance but requires validation in other cases where `layout_ready` is explicitly tested as a prerequisite for `preview`.
</trajectory_skill>

<trajectory_skill id="CU05-R13">


### Provisional Skill: Print Installation Sequence

**Supported Rules**  
- To achieve `print_ready`, installing `runtime_ready` first is necessary, as it was the foundational component in this trajectory.  
- Subsequent installations of `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` likely provide prerequisites for `print_ready`, though dependencies are not explicitly documented in the task context.  
- Direct installation of `print_ready` succeeds only after these intermediate components are installed, as observed in this case.  

**Applicability**  
- This sequence applies to work orders requiring `print_ready` when starting from a blank image (no pre-existing outputs).  
- Reordering or omitting components (e.g., skipping `runtime_ready`) is untested and may fail, but the evidence does not rule it out.  

**Unresolved Cases**  
- The task context does not specify explicit dependencies between components. Alternative paths (e.g., installing `print_ready` directly if prerequisites are met via other means) remain possible but unverified.  
- The necessity of all intermediate components (e.g., `glyph_ready`, `raster_ready`) for `print_ready` is inferred from this single example and not confirmed as universal.  

**Observations**  
- The trajectory successfully installed `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `raster_ready` → `print_ready` in sequence, with no irreversible failures.  
- Submission occurred only after all required outputs were confirmed in `available_outputs`.  

**Preserved Alternatives**  
- Independent installations (e.g., `install_runtime` and `install_print` without intermediate steps) may be valid in other contexts but were not tested here.  
- The role of `work_units` and `remaining_calls` in prioritizing steps is not fully constrained by this example.
</trajectory_skill>

<trajectory_skill id="CU05-R14">


### Provisional Skill: Print Installation Prerequisites

**Observed Conditions**  
- The work order required `print_ready`, starting with `runtime_ready` already present.  
- Installing `export_ready` failed due to a "missing_processing_prerequisite," indicating dependencies not met.  
- Intermediate steps installed `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` without failure, suggesting these components do not directly depend on `export_ready`.  

**Supported Rules**  
1. **Direct Installation of Print**: The required output `print_ready` can be achieved by directly installing the `Print` component via `install_print`, bypassing unrelated components like `Export`.  
2. **Dependency Validation**: Installing a component (e.g., `export`) requires verifying its prerequisites are met. The failure to install `export` confirms that its dependencies (unspecified in this case) were unfulfilled.  

**Untested Possibilities**  
- Whether `install_print` has hidden prerequisites not explicitly listed in the tool descriptions.  
- Whether other components (e.g., `Layout`, `Runtime`) are required for `print_ready` but were not tested here.  

**Alternative Explanations**  
- The failure to install `export` might stem from a missing dependency not present in the starting stock (e.g., `layout_ready`).  
- The `Print` component might require `export_ready` as a prerequisite, but this was not validated in this trajectory.  

**Actionable Insight**  
Prioritize installing `print_ready` directly via `install_print` if no prerequisites are explicitly required. Avoid speculative installations (e.g., `export`) without confirming dependencies.
</trajectory_skill>

<trajectory_skill id="CU05-R15">


### Provisional Skill: Raster Dependency Chain

**Observed Rule:**  
To install the `raster_ready` component, the trajectory required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` in sequence. These components were installed incrementally before `install_raster` succeeded, suggesting a dependency chain where Raster relies on these prerequisites.

**Applicability:**  
This rule applies to this instance, where the successful delivery of `raster_ready` required installing all preceding components. The `inspect` tool could confirm available outputs to infer missing prerequisites in future tasks.

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether fewer components (e.g., only `runtime_ready`) could suffice for `raster_ready` in other scenarios.  
- **Ruled Out:** Installing `raster_ready` without first installing `runtime_ready`, `glyph_ready`, `font_ready`, or `text_ready` would void the image (as seen in this case, where all were installed before Raster).  

**Alternative Explanations Preserved:**  
The dependency chain might be specific to this work order’s configuration. Other instances might have different prerequisites or reuse existing outputs from `starting_stock`. Always verify with `inspect` before installing components.
</trajectory_skill>

<trajectory_skill id="CU05-R16">


### Provisional Skill: Raster Installation Prerequisites and Submission Timing

**Observed Rules:**
1. **Raster Installation Dependency**: The `install_raster` tool successfully produced `raster_ready` when executed after `runtime_ready` (already present in starting_stock). This confirms that `runtime_ready` is a prerequisite for `raster_ready`.
2. **Submission Timing**: The work order could have been completed at **step 5** (after `raster_ready` was available) by calling `submit_installation`, as the required output was met. Continuing to install unrelated components (e.g., `install_preview`) introduced unnecessary risks.

**Unresolved Cases:**
- The exact dependencies for `install_preview` are unclear. The failure at step 6 (`missing_processing_prerequisite`) could stem from missing dependencies (e.g., `layout_ready`, `font_ready`, or others not explicitly listed in the task context). However, this is **not tested** in this trajectory, as the required output (`raster_ready`) was already achieved.

**Alternative Explanations:**
- The `install_preview` failure might have been avoidable if submission occurred at step 5. The trajectory demonstrates that installing components beyond the required output increases the risk of voiding the image due to untested dependencies.

**Applicability:**
- Future tasks should prioritize **submitting immediately when required_output is met**, avoiding extraneous installations unless explicitly required by the task. Raster installation depends on `runtime_ready` and does not require other components like `font_ready` or `layout_ready`.
</trajectory_skill>

<trajectory_skill id="CU05-R17">


### Provisional Skill: Screen Installation Dependency Sequence

**Observed Rule**:  
To achieve `screen_ready`, the trajectory demonstrates a sequence requiring prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `raster_ready` in that order, followed by `install_screen`.

**Applicability**:  
This sequence was successful in the observed episode, suggesting potential dependencies between components. However, the public instructions do not explicitly document these dependencies, so this rule is provisional.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative installation orders (e.g., skipping `glyph` or `text`) or fewer prerequisites might still work. This single example cannot confirm necessity or exclusivity of the observed sequence.  
- **Evidence-Ruled-Out Cases**: Installing `screen` directly without prior installation of `runtime`, `glyph`, `font`, `text`, and `raster` would likely fail (as seen in the trajectory’s successful buildup to `screen_ready`). However, this remains untested in this instance.

**Preserved Alternatives**:  
Other dependencies or optimizations (e.g., reusing `runtime_ready` from starting_stock if available) are not excluded by this evidence. The skill emphasizes observed success but avoids asserting universal rules.
</trajectory_skill>

<trajectory_skill id="CU05-R18">


### Provisional Skill: Screen Installation Prerequisites

**Observed Rules**:  
- Installing `screen_ready` requires more than just `runtime_ready`, `font_ready`, and `glyph_ready` (as demonstrated by the failed attempt in the trajectory).  
- The failure occurred despite meeting these three prerequisites, indicating an **untested dependency** exists for `screen_ready`.  

**Applicability**:  
- The trajectory confirms that `screen_ready` cannot be installed without addressing an additional, unidentified prerequisite.  
- Independent installations (e.g., `install_font`, `install_glyph`) are valid but insufficient for `screen_ready` in this context.  

**Unresolved Cases**:  
- **Untested Possibility**: A missing component (e.g., `layout_ready`, `preview_ready`, or another tool) may be required for `screen_ready`.  
- **Ruled Out**: The failure rules out the sufficiency of `runtime_ready` + `font_ready` + `glyph_ready` for `screen_ready`.  

**Preserved Alternatives**:  
- The dependency graph for `screen_ready` remains partially unknown. Future tasks should test whether installing additional components (e.g., `layout`, `preview`) resolves the prerequisite issue.
</trajectory_skill>

<trajectory_skill id="CU05-R19">


### Provisional Skill: Text Installation Sequence

**Supported Rules:**  
- To achieve `text_ready`, install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, and finally `install_text`. This sequence was successful in the observed trajectory and aligns with the requirement to install missing prerequisites before the target output.  
- Submission (`submit_installation`) must occur only after all required outputs (`text_ready`) are confirmed in `available_outputs`.  

**Applicability:**  
- This sequence assumes dependencies exist between `runtime`, `glyph`, `font`, and `text` components, as installing `text` without prior installation of these components would likely fail (per the irreversible failure rule).  
- The order of independent installations (e.g., `glyph` before `font`) may be flexible, but this trajectory demonstrates one valid path.  

**Unresolved Cases:**  
- No evidence confirms whether reordering `glyph` and `font` installations would succeed or fail.  
- The necessity of `runtime`, `glyph`, and `font` as strict prerequisites for `text` is inferred from this single successful case but remains unproven for all scenarios.  

**Observations from Trajectory:**  
- Installing `runtime`, `glyph`, `font`, and `text` in sequence produced `text_ready` without voiding the image.  
- Submission was valid only after `text_ready` was confirmed.  

**Untested Possibilities:**  
- Alternative installation orders (e.g., `font` before `glyph`) may work if dependencies are not strictly enforced.  
- Whether `runtime`, `glyph`, or `font` are strictly required for `text` remains unverified.  

**Preserved Alternatives:**  
- The system may allow skipping non-critical components if the target output (`text_ready`) can be achieved through other means.  
- Independent installations (e.g., `export` or `preview`) could be interleaved if they do not conflict with the required sequence.
</trajectory_skill>

<trajectory_skill id="CU05-R20">


### Provisional Skill: Text Installation Prerequisites and Submission Timing

**Supported Rules:**
- **Text Installation Dependency Chain**: The trajectory confirms that `text_ready` can be achieved by installing `install_glyph` → `install_font` → `install_text` in sequence, assuming `runtime_ready` is already present (as per starting_stock). This chain succeeded without voiding the image.
- **Submission Timing**: Once `text_ready` is achieved (step 3), the work order's required output is fulfilled. Submission should occur immediately to avoid unnecessary actions that may trigger voids (e.g., installing unrelated components like `screen` in step 4).

**Applicability:**
- This sequence applies to tasks where `text_ready` is the sole required output and `runtime_ready` is pre-existing. It avoids voiding the image by preventing redundant or unrelated installations.

**Unresolved Cases:**
- **Prerequisite for Screen**: The failure of `install_screen` (step 4) indicates a missing prerequisite, but the specific dependency (e.g., `display_ready`, `layout_ready`) is not identified in the evidence. Alternative explanations include untested dependencies or resource exhaustion.
- **Alternative Paths**: The trajectory does not test whether installing `text_ready` directly (skipping `glyph` and `font`) would succeed, as the evidence rules out this sequence due to the observed dependency chain.

**Observations:**
- Steps 1–3 validated the `glyph` → `font` → `text` dependency chain.
- Step 4 demonstrated that `install_screen` fails due to an unmet prerequisite, but this is unrelated to the task's required output.
</trajectory_skill>