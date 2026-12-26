<trajectory_skill id="CU08-R01">


### Provisional Skill: Export Installation Dependency

**Observed Conditions**:  
- The `export_ready` output was successfully achieved by installing the `install_export` component **after** runtime was already present (`runtime_ready` in starting_stock).  
- No irreversible failure occurred during installation, and submission succeeded.  
- Other components (e.g., `font`, `glyph`, `layout`) were installed prior to `export`, but their presence was not explicitly required for `export_ready` in this case.  

**Supported Rule**:  
- **Runtime is a prerequisite for Export**: The `runtime_ready` state in starting_stock enabled the successful installation of `export_ready` without voiding the image.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Whether other components (e.g., `font`, `layout`) are optional or required for `export_ready` in different configurations.  
- **Ruled Out**: Installing `export` without `runtime_ready` would void the image (per instructions), but this was not tested here.  

**Alternative Explanations**:  
- The trajectory may have included redundant steps (e.g., installing `font`, `glyph`) that were not strictly necessary for `export_ready`. Future tasks should prioritize minimal steps by verifying if `runtime_ready` alone suffices for `export`.  

**Applicability**:  
- Install `export` directly if `runtime_ready` is present. Avoid unnecessary installations unless dependencies are explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="CU08-R02">


### Provisional Skill: Export Prerequisite Dependency

**Observed Rule:**  
Installing `install_export` fails if a prerequisite component (e.g., `layout_ready`) is missing, even if unrelated components like `font_ready` or `text_ready` are present. The trajectory shows that installing `export_ready` directly after `font_ready` and `text_ready` triggered a `missing_processing_prerequisite` error, implying a dependency on an uninstalled component.

**Applicability:**  
- **Untested Possibility:** The missing prerequisite could be `layout_ready` (common in export workflows) or another unlisted component.  
- **Evidence-Ruled Out:** The failure was not due to insufficient work units, duplicate installations, or invalid action format. The error explicitly cited a missing prerequisite, not resource exhaustion or redundant steps.

**Unresolved Cases:**  
- No evidence confirms whether `layout_ready` is the required dependency or if other components (e.g., `raster_ready`, `print_ready`) might also be prerequisites.  
- The initial stock included `glyph_ready` and `runtime_ready`, but their relevance to `export_ready` is untested in this case.

**Preserved Alternatives:**  
- The failure could stem from an uninstalled dependency not listed in the trajectory (e.g., `layout_ready`).  
- Reordering installations (e.g., installing `layout_ready` before `export_ready`) might resolve the issue, but this remains unverified.  

**Action Guidance:**  
Install `layout_ready` before attempting `install_export` to satisfy potential dependencies. Avoid assuming all prerequisites are met without explicit validation via `inspect`.
</trajectory_skill>

<trajectory_skill id="CU08-R03">


### Provisional Skill: Font Installation Dependency Chain

**Observed Rule:**  
To achieve `font_ready`, the sequence **install_runtime → install_glyph → install_font** is effective when starting from an image with no pre-installed components. This path successfully produced `font_ready` without voiding the image, suggesting a dependency chain where `font_ready` requires prior installation of `runtime_ready` and `glyph_ready`.

**Applicability:**  
This rule applies to scenarios where the starting image has no ready outputs and the required output is `font_ready`. The observed steps indicate that intermediate components (`runtime` and `glyph`) must be installed before `font`.

**Unresolved Cases:**  
- **Untested Possibility:** The dependency chain may not be universal. For example, if `font_ready` could be achieved directly without `runtime` or `glyph` in other contexts (e.g., if prerequisites were already met).  
- **Alternative Explanations:** The success of this sequence might be coincidental or due to unmentioned dependencies. The tools’ descriptions do not explicitly state prerequisites, so other valid paths (e.g., installing `font` first if prerequisites were preloaded) remain plausible in different scenarios.

**Evidence Summary:**  
The trajectory confirms that installing `runtime`, `glyph`, and `font` in sequence achieved the goal. However, the evidence does not rule out alternative dependency structures or preloaded prerequisites in other cases.
</trajectory_skill>

<trajectory_skill id="CU08-R04">


### Provisional Skill: Font Installation Dependency

**Observed Conditions:**  
- The required output `font_ready` was achieved by directly installing the `install_font` component (Step 2).  
- Installing `install_glyph` (Step 1) and `install_text` (Step 3) did not interfere with the Font installation but added unrelated outputs.  
- Attempting to install `install_pdf` (Step 4) failed due to a **missing processing prerequisite**, which was not explicitly identified in the trajectory.  

**Supported Rules:**  
1. **Direct Installation Sufficiency:** The `font_ready` goal can be fulfilled by installing the Font component alone, without unnecessary intermediate steps (e.g., `install_glyph`).  
2. **Prerequisite Enforcement:** Installing components with unmet dependencies (e.g., `install_pdf`) voids the image, even if prior steps succeeded.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether other components (e.g., `install_text`) have implicit dependencies on Font or Runtime.  
- **Ruled Out:** The assumption that `install_pdf` could be installed without prerequisites (its failure confirms a dependency gap).  

**Alternative Explanations Preserved:**  
- The missing prerequisite for `install_pdf` could involve unlisted components (e.g., `layout_ready`, `raster_ready`) or resource constraints (e.g., insufficient work units).  
- The initial `install_glyph` step may have been redundant or part of a misordered workflow.  

**Applicability:**  
For future tasks requiring `font_ready`, prioritize installing `install_font` directly. Avoid installing unrelated components unless their prerequisites are explicitly confirmed. If additional outputs are needed, inspect available resources first to validate dependencies.
</trajectory_skill>

<trajectory_skill id="CU08-R05">


### Provisional Skill: Glyph Installation Dependency on Runtime

**Supported Rule:**  
In this instance, installing the `Runtime` component before `Glyph` was necessary to achieve a successful outcome. The trajectory shows that `install_runtime` was executed first, followed by `install_glyph`, which produced `glyph_ready` without voiding the image. This suggests that `Runtime` may be a prerequisite for `Glyph` in this context.

**Applicability:**  
- **Observations:** The sequence `install_runtime → install_glyph` succeeded, while attempting to install `Glyph` directly (if attempted) would likely fail due to missing prerequisites. The absence of errors during this sequence supports the inferred dependency.  
- **Constraints:** The `common_instructions` prohibit installing components with missing prerequisites, implying that dependencies must be resolved in a specific order. This case aligns with that rule.  

**Unresolved Cases:**  
- **Untested Possibility:** The trajectory does not confirm whether `Glyph` could be installed independently of `Runtime` in other scenarios. Alternative explanations (e.g., `Runtime` being coincidentally installed first) remain plausible.  
- **Evidence-Ruled-Out Possibility:** Installing `Glyph` without first installing `Runtime` would violate the observed dependency and likely result in image voiding, as seen in other failed episodes where prerequisites were missing.  

**Preserved Alternatives:**  
- Other dependencies (e.g., `Layout` or `Text`) might also be prerequisites for `Glyph` in different configurations.  
- The observed success could be due to `Runtime` enabling system resources rather than a direct dependency.  

This skill emphasizes the inferred `Runtime → Glyph` sequence but cautions against generalizing it beyond this instance.
</trajectory_skill>

<trajectory_skill id="CU08-R06">


### Provisional Skill: Glyph Installation Prerequisites and Component Dependencies

**Observed Conditions:**
- The initial state included `runtime_ready` (supplied).
- Installing `glyph_ready` (target output) was successful in Step 1.
- Subsequent installations of `font_ready`, `text_ready`, and `screen_ready` did not void the image.
- Attempting to install `print_ready` in Step 5 caused irreversible failure due to a **missing processing prerequisite**.

**Supported Rules:**
1. **Target-Focused Installation**: Only components required for the target output (`glyph_ready`) need installation. Extra components (e.g., `font`, `text`, `screen`, `print`) may introduce unmet dependencies.
2. **Dependency Violations**: Installing `print_ready` failed because its prerequisites (unspecified in the tool definitions) were not met. This suggests dependencies exist between components not explicitly documented in the tool descriptions.

**Untested Possibilities:**
- The missing prerequisite for `print_ready` could be a component not installed (e.g., `layout_ready`, `raster_ready`, or `export_ready`), but this remains unconfirmed.
- The failure might also stem from resource exhaustion (work units or release candidates), though the trajectory shows sufficient resources remained after Step 4.

**Unresolved Cases:**
- The exact dependencies for `print_ready` and other components are not defined in the toolset, leaving ambiguity about required installation order.
- Whether `font_ready`, `text_ready`, or `screen_ready` indirectly depend on `glyph_ready` (or vice versa) is unverified.

**Alternative Explanations:**
- The failure could be unrelated to dependencies (e.g., a tool-specific bug), but the evidence rules out that the prerequisite issue was a false positive.
</trajectory_skill>

<trajectory_skill id="CU08-R07">


### Provisional Skill: Layout Installation Sequence

**Observed Rule:**  
To achieve `layout_ready`, install `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` in sequence. This order was successful in the trajectory, with each component installed only after prior steps completed. Submission occurred after all required outputs were ready.

**Applicability:**  
- **Supported Dependency Chain:** The trajectory implies `layout_ready` may depend on `runtime`, `glyph`, `font`, and `text` being installed first (as they were present when `layout` was installed).  
- **Submission Timing:** Submit only when all required outputs (e.g., `layout_ready`) are explicitly listed in `available_outputs`.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not confirm whether earlier components (e.g., `runtime`, `glyph`) are strictly required for `layout`, or if they were installed coincidentally. Other sequences might work.  
- **Untested Possibilities:** Installing `layout` directly without prior components (e.g., skipping `runtime` or `glyph`) was not attempted here. The evidence rules out installing `layout` before `runtime` in this case, but this may not apply universally.  

**Preserved Constraints:**  
- Reuse existing outputs (e.g., `runtime_ready` from step 1 was retained for later steps).  
- Avoid installing components already present (e.g., no redundant installs in this trajectory).  

**Note:** This skill is provisional. A single example cannot confirm strict dependencies or exclusions. Future tasks should test alternative sequences and validate dependencies explicitly.
</trajectory_skill>

<trajectory_skill id="CU08-R08">


### Provisional Skill: Layout Installation Prerequisites

**Supported Rule**:  
To achieve `layout_ready`, install the `Layout` component **after** ensuring `runtime_ready` is present (as it was in the starting stock). No other components are required for this specific task.

**Applicability**:  
- The trajectory confirms `layout_ready` was successfully installed in **step 4** after `runtime_ready` was already present.  
- Subsequent installations (e.g., `install_screen`, `install_export`) were unnecessary and led to a failure due to `missing_processing_prerequisite` when installing `export`.  

**Unresolved Cases**:  
- The exact prerequisites for `export` are unspecified in the context, so its failure cannot be fully interpreted without additional dependency rules.  
- Alternative paths (e.g., installing `export` first) remain untested and could theoretically succeed if prerequisites were met.  

**Observations**:  
- Installing only `Layout` (with `runtime_ready` already present) fulfills the required output.  
- Extra installations void the image, emphasizing the need to avoid redundant steps.  

**Preserved Explanations**:  
- The failure in **step 6** rules out installing `export` without its prerequisites but does not confirm what those prerequisites are.  
- The task could have succeeded by submitting after **step 4** (when `layout_ready` was achieved).
</trajectory_skill>

<trajectory_skill id="CU08-R09">


### Provisional Skill: PDF Installation Dependency Sequence

**Observed Rule**:  
To achieve `pdf_ready`, the trajectory demonstrates a sequence requiring prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready` in that order. This sequence was sufficient for successful PDF installation and submission.

**Applicability**:  
- **Prerequisite Inference**: The trajectory implies that `pdf_ready` depends on all preceding components being installed. This aligns with the rule that installing a component with missing prerequisites voids the image, suggesting these steps were necessary to avoid failure.  
- **Resource Constraints**: The initial `starting_stock` had no ready components, so all installations were mandatory. The order may reflect implicit dependencies (e.g., `runtime_ready` as a base requirement).

**Unresolved Cases**:  
- **Alternative Paths**: The evidence does not rule out shorter sequences or parallel installations. For example, `glyph_ready` and `font_ready` might not be strictly required, or their order could be swapped.  
- **Untested Possibilities**: It is unconfirmed whether subsets of these components (e.g., omitting `raster_ready`) could suffice for `pdf_ready` in other scenarios.  

**Preserved Explanations**:  
- The success of this trajectory does not prove that all listed components are *always* required for `pdf_ready`. Other configurations might exist, but this sequence is validated for this instance.  

**Action Guidance**:  
Reuse completed outputs (e.g., `runtime_ready`) if available. Install only missing components for `pdf_ready`, prioritizing the observed sequence if no prior state is known. Inspect first to avoid redundant installations.
</trajectory_skill>

<trajectory_skill id="CU08-R10">


### Provisional Skill: PDF Installation Prerequisites

**Observed Conditions:**
- Installing `pdf_ready` failed with a "missing_processing_prerequisite" error after `font_ready` and `glyph_ready` were successfully installed.
- The initial stock included `runtime_ready`, but no other components were present before the steps began.
- The failure occurred despite installing `font_ready` and `glyph_ready`, indicating these alone are insufficient for `pdf_ready`.

**Supported Rules:**
- **Dependency Requirement:** `pdf_ready` requires at least one additional prerequisite beyond `font_ready` and `glyph_ready`. The evidence rules out Font and Glyph being the sole dependencies.
- **Installation Order:** Independent installations (e.g., Font, Glyph) do not inherently block `pdf_ready` if prerequisites are met, but the error confirms a missing dependency.

**Untested Possibilities:**
- A component like `layout_ready` or `raster_ready` might be required for `pdf_ready` (not tested in this trajectory).
- The `runtime_ready` in the initial stock might interact with other components to unlock `pdf_ready`, but this remains unverified.

**Alternative Explanations:**
- The failure could stem from a missing prerequisite not listed in the available tools (e.g., a hidden dependency).
- The order of installing `font_ready` and `glyph_ready` might matter, but the error message points to a missing component, not an order issue.

**Actionable Insight:**
To install `pdf_ready`, ensure all required prerequisites (beyond Font and Glyph) are present. Test dependencies like `layout_ready` or `raster_ready` in future attempts.
</trajectory_skill>

<trajectory_skill id="CU08-R11">


### Provisional Skill: Preview Installation Dependency Chain

**Supported Rules**  
1. **Sequential Prerequisite Installation**: To achieve `preview_ready`, the trajectory demonstrates that installing `runtime_ready` (step 1), followed by `glyph_ready` (step 2), `font_ready` (step 3), `text_ready` (step 4), `screen_ready` (step 5), and finally `preview_ready` (step 6) is a valid sequence.  
2. **Resource Conservation**: Installing only required components (no redundant steps) and submitting immediately after `preview_ready` was achieved minimized calls and preserved work units.  

**Applicability**  
- This sequence applies when `preview_ready` is the sole required output and no prior components are preloaded.  
- The order suggests dependencies: `preview_ready` requires `screen_ready`, which may depend on `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`.  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative orders (e.g., installing `font_ready` before `glyph_ready`) or skipping components (e.g., if `text_ready` is optional) are not ruled out by this evidence.  
- **Dependency Ambiguity**: The explicit dependencies between components (e.g., whether `screen_ready` requires `runtime_ready`) are not documented in the task context.  

**Observations**  
- The trajectory confirms that installing all intermediate components in the observed order succeeded.  
- Installing `preview_ready` directly without prior steps would have failed (as evidenced by the necessity of prior steps).  

**Preserved Alternatives**  
- Other installation sequences or subsets of components may work if dependencies differ.  
- The absence of explicit dependency rules in the task context leaves room for alternative interpretations.
</trajectory_skill>

<trajectory_skill id="CU08-R12">


### Provisional Skill: Preview Installation Dependency

**Observed Rule**:  
The `install_preview` tool requires the `layout_ready` output to be present before execution. Installing `preview_ready` without prior installation of `layout_ready` results in irreversible failure due to a missing processing prerequisite.

**Applicability**:  
- **Established**: The trajectory shows that attempting `install_preview` without `layout_ready` (despite having `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready`) caused the work order to end with a "missing_processing_prerequisite" error. This confirms `layout_ready` is a required prerequisite for `preview_ready`.  
- **Untested Possibility**: Other components (e.g., `raster_ready`, `pdf_ready`) might also be prerequisites for `preview_ready`, but the evidence does not rule them out.  

**Unresolved Cases**:  
- The exact set of prerequisites for `preview_ready` is not fully specified in the public context. While `layout_ready` is confirmed as required, the possibility of additional dependencies remains untested.  

**Preserved Alternatives**:  
- The failure could theoretically stem from a missing resource (e.g., insufficient `work_units`), but the error message explicitly cites a "missing_processing_prerequisite," which aligns with the observed dependency on `layout_ready`.  

**Action Guidance**:  
Install `layout_ready` before attempting `install_preview` to satisfy prerequisites. Reuse existing outputs (`runtime_ready`, etc.) where applicable.
</trajectory_skill>

<trajectory_skill id="CU08-R13">


### Provisional Skill: Print Installation Sequence

**Observed Rule:**  
To achieve `print_ready`, install components in the order:  
`runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `print_ready`.  

**Applicability:**  
- The trajectory shows sequential installation of these components without voiding the image, suggesting no conflicts or missing prerequisites in this case.  
- `runtime_ready` was installed first, possibly as a foundational dependency. Subsequent components (glyph, font, text, layout, raster) may be intermediate dependencies for `print_ready`.  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative installation orders (e.g., skipping `glyph_ready` or reordering `font_ready` and `text_ready`) might still succeed if dependencies are not strictly enforced here.  
- **Ruled Out:** Installing `print_ready` directly without prior components would void the image (as seen in the trajectory, where each step built incrementally).  

**Preserved Alternatives:**  
- The example does not confirm whether `runtime_ready` is strictly required for all subsequent components or if some steps (e.g., `glyph_ready`) are optional.  
- No evidence rules out independent installations of non-overlapping components (e.g., `export_ready` or `preview_ready`) in parallel.  

**Note:** This sequence is provisional and specific to the observed trajectory. Future tasks must validate dependencies explicitly.
</trajectory_skill>

<trajectory_skill id="CU08-R14">


### Provisional Skill: Print Installation Dependency Check

**Observed Rules**:  
- Installing `print_ready` requires prerequisite components beyond `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `screen_ready`.  
- The failure at step 5 (`install_print`) confirms that a missing prerequisite exists for `print_ready`, though the exact dependency is unresolved.  

**Applicability**:  
- Prior installations of non-conflicting components (Glyph, Font, Text, Screen) do not satisfy `print_ready`'s requirements.  
- The system does not void the image for installing redundant components (e.g., `runtime_ready` was already present).  

**Unresolved Cases**:  
- **Untested Possibility**: `print_ready` might depend on an uninstalled component (e.g., `layout_ready`, `raster_ready`, or `export_ready`).  
- **Evidence-Ruled-Out**: The failure rules out the possibility that `print_ready` can be installed with only the components explicitly listed in the trajectory (Glyph, Font, Text, Screen, Runtime).  

**Alternative Explanations**:  
- The missing prerequisite could be a supplier-locked dependency not listed in `starting_stock` (e.g., a hidden dependency on `layout_ready`).  
- The order of installation might matter, but the trajectory does not test alternative sequences.  

**Preserved Inputs**:  
- `runtime_ready` is a valid starting state.  
- Independent operations (e.g., installing `glyph_ready` first) do not invalidate the work order unless they conflict with prerequisites.  

**Goal Scope**:  
- Focus on identifying and installing the unresolved prerequisite for `print_ready` before re-attempting installation.
</trajectory_skill>

<trajectory_skill id="CU08-R15">


### Provisional Skill: Raster Installation Sequence

**Supported Rule**:  
Installing the `raster_ready` component requires executing `install_raster` after ensuring prerequisite components (Runtime, Glyph, Font, Text, Layout) are already installed. Observations from the trajectory show these components were installed in sequence before `install_raster` succeeded, suggesting a dependency chain. However, the evidence does not confirm whether these components are strictly required for `raster_ready` or merely coincidentally installed.

**Applicability**:  
- **Confirmed**: `install_raster` must be executed to achieve `raster_ready`.  
- **Unresolved**: Whether intermediate components (Runtime, Glyph, Font, Text, Layout) are prerequisites or optional. The trajectory shows they were installed first, but no failure occurred when skipping them in this case.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Untested**: Installing `raster_ready` independently (without prior components) might succeed or fail. The trajectory does not test this.  
- **Ruled Out**: Installing `raster_ready` after voiding the image (e.g., reinstalling an already-ready component) would fail, as per the "single-use" rule.  

**Alternative Explanations**:  
The observed sequence may reflect a recommended workflow rather than strict dependencies. Future tasks should test whether `install_raster` can succeed without prior installations of Runtime, Glyph, etc., to confirm independence.
</trajectory_skill>

<trajectory_skill id="CU08-R16">


### Provisional Skill: Raster Dependency for Task Completion

**Observed Conditions:**
- The required output `raster_ready` was not present in the initial `starting_stock`.
- Installing unrelated components (Glyph, Font, Text, Layout, Screen) did not produce `raster_ready`.
- Attempting to install `install_pdf` failed with `missing_processing_prerequisite`, indicating a dependency chain not satisfied by the current steps.
- The task failed because `raster_ready` was never installed, despite the goal explicitly requiring it.

**Supported Rules:**
- To achieve `raster_ready`, the `install_raster` tool must be invoked directly, as no other component installation produces it.
- Installing components with no dependency on `raster_ready` (e.g., Font, Text) does not fulfill the task goal.
- The failure to install `pdf_ready` suggests that `install_pdf` may depend on prerequisites not met (e.g., `raster_ready` or other untested dependencies).

**Unresolved Cases:**
- Whether `install_pdf` depends on `raster_ready` (untested, as the task ended before verification).
- Whether other components (e.g., `layout_ready`) indirectly enable `raster_ready` (not observed in this trajectory).

**Alternative Explanations Preserved:**
- The `install_raster` tool might require a missing prerequisite not identified in the trajectory (e.g., `runtime_ready` alone is insufficient).
- The task might have required a different sequence of installations (e.g., `install_raster` first, then others). 

**Conclusion:**  
The trajectory establishes that `install_raster` is necessary for `raster_ready`, but the evidence does not confirm whether other dependencies (e.g., for `pdf_ready`) are resolved by installing `raster` alone. Future tasks should prioritize installing `raster` directly if `raster_ready` is the goal.
</trajectory_skill>

<trajectory_skill id="CU08-R17">


### Provisional Skill: Screen Installation Dependency Inference

**Observed Rule**:  
The `install_screen` tool successfully produced `screen_ready` **only after** installing `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready` in sequence. This suggests a potential dependency chain:  
`runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `screen_ready`.  

**Applicability**:  
- The trajectory confirms that installing `screen_ready` required prior installation of `runtime`, `glyph`, `font`, and `text` components.  
- The order of installation (Runtime → Glyph → Font → Text → Screen) was critical to avoid irreversible failure.  

**Unresolved Cases**:  
- **Untested Possibilities**:  
  - Could `screen_ready` be achieved with fewer components (e.g., skipping `glyph` or `text`)?  
  - Could the installation order be reordered (e.g., `font` before `glyph`)?  
- **Ruled Out by Evidence**:  
  - Installing `screen` without `runtime_ready` would fail (as `runtime` was installed first in this case).  
  - Installing `screen` before `font` or `text` would fail (as observed in this trajectory, where `screen` was installed only after all prior steps).  

**Preserved Alternatives**:  
- The dependency graph is inferred but not explicitly defined by the task rules.  
- Other components (e.g., `layout`, `export`) were not tested in this scenario.  

**Action Guidance**:  
Reuse completed outputs (`runtime_ready`, `font_ready`, etc.) to avoid redundant work units. Submit only when `screen_ready` is confirmed in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="CU08-R18">


### Provisional Skill: Screen Installation Prerequisites

**Observed Rule**:  
Installing `screen_ready` requires fulfilling unlisted prerequisites beyond `runtime_ready`, `glyph_ready`, and `font_ready`. The attempt to install `screen_ready` directly after `font_ready` failed with a "missing_processing_prerequisite" error, indicating dependencies not met.

**Applicability**:  
- **Established**: The trajectory confirms that `screen_ready` cannot be installed without additional prerequisites (e.g., `layout_ready` or others) when `runtime_ready` is already present.  
- **Untested Possibility**: A different installation order (e.g., installing `layout_ready` first) might resolve the missing prerequisite.  
- **Evidence-Ruled Out**: Installing `screen_ready` with only `runtime_ready`, `glyph_ready`, and `font_ready` is insufficient.  

**Unresolved Cases**:  
- The exact dependencies for `screen_ready` are not explicitly documented in the tool descriptions.  
- Alternative paths (e.g., installing `layout_ready` before `screen_ready`) remain untested in this instance.  

**Preserved Inputs**:  
- `runtime_ready` is a base requirement.  
- Independent installations (e.g., `install_glyph`, `install_font`) do not interfere with `screen_ready` prerequisites unless they conflict with unlisted dependencies.  

**Goal Scope**:  
Focus on identifying and installing all implicit prerequisites for `screen_ready` before attempting its installation.
</trajectory_skill>

<trajectory_skill id="CU08-R19">


### Provisional Skill: Text Component Installation Sequence

**Supported Rules:**  
- To achieve `text_ready`, install `runtime_ready` first, followed by `glyph_ready`, `font_ready`, and finally `install_text`.  
- Each component installation must be attempted only if its prerequisite outputs are not already present (as inferred from the step-by-step addition of outputs in the trajectory).  
- Submission (`submit_installation`) is valid only when all required outputs (e.g., `text_ready`) are present in `available_outputs`.  

**Applicability:**  
- This sequence was successful in this instance, suggesting potential dependencies between `runtime`, `glyph`, `font`, and `text` components.  
- The order of independent installations (e.g., `install_glyph` before `install_font`) may be reordered if no conflicts arise, per the "independent legal installations may be reordered" rule.  

**Unresolved Cases:**  
- **Untested Possibility:** Could `text_ready` be achieved without installing `glyph_ready` or `font_ready`? (Not ruled out by this evidence.)  
- **Ruled Out:** Installing `text` before `runtime` would void the image (per the "installing with a missing prerequisite" rule), but this was not tested here.  

**Preserved Alternatives:**  
- Other dependency chains (e.g., `runtime` → `font` → `glyph` → `text`) may also work, but this trajectory confirms one valid path.  
- The necessity of `glyph_ready` and `font_ready` for `text_ready` remains provisional and requires further testing.
</trajectory_skill>

<trajectory_skill id="CU08-R20">


### Provisional Skill: Component Installation Prerequisite Validation

**Supported Rules**  
- **Observations Establish**: Installing components like `glyph`, `font`, and `text` can proceed sequentially without immediate failure when `runtime_ready` is already present.  
- **Untested Possibility**: The failure to install `raster` indicates a missing prerequisite, but the specific dependency (e.g., `layout_ready`, `export_ready`, or another component) is not confirmed by this trajectory.  
- **Evidence Rules Out**: Installing a component with unmet prerequisites (e.g., `raster` in this case) permanently voids the image, as demonstrated by the irreversible failure when attempting `install_raster`.  

**Applicability**  
- Prioritize installing components with known dependencies first (e.g., `runtime_ready` must be present before most tools).  
- Avoid installing components like `raster` unless prerequisites are explicitly verified via `inspect` or prior successful installations.  

**Unresolved Cases**  
- The exact prerequisite for `raster` remains unspecified. Alternative explanations include dependencies on `layout`, `export`, or other untested components.  
- No evidence confirms whether reordering installations (e.g., installing `layout` before `raster`) would resolve the failure.  

**Preserved Alternatives**  
- The failure could stem from a missing component not listed in `available_outputs` (e.g., a hidden dependency).  
- The `missing_processing_prerequisite` error may apply to other components not tested in this trajectory.
</trajectory_skill>