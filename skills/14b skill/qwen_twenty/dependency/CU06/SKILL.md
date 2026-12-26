<trajectory_skill id="CU06-R01">


### Provisional Skill: Export Dependency Sequence

**Observed Rule**:  
To achieve `export_ready`, the trajectory installed `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready` sequentially before installing `export_ready`. This suggests a possible inferred dependency chain where earlier components (Runtime, Glyph, Font, Text, Layout, PDF) are prerequisites for Export in this instance.

**Applicability**:  
- The observed steps indicate that installing these components in this order enabled successful Export installation.  
- The work order succeeded only after all prior components were installed, implying they may be required for Export to function.  

**Unresolved Cases**:  
- **Untested Possibility**: Other sequences (e.g., skipping some components) might also work if dependencies are not strictly enforced.  
- **Evidence-Ruled-Out**: Installing Export directly without prior components would fail (as seen in this case, where Export was installed *after* others, not before).  

**Preserved Alternatives**:  
- The tools do not explicitly define dependencies, so this sequence is provisional. Future tasks may require testing if components like `runtime_ready` or `pdf_ready` are strictly required for Export.  
- Independent installations (e.g., installing `preview_ready` first) might be valid in other scenarios.  

**Key Constraint**:  
Installation order matters here, but this is derived from a single example. Always verify dependencies in new contexts.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


### Provisional Skill: Export Dependency Resolution

**Observed Rules**:  
- Installing `export_ready` requires prerequisites beyond `font_ready`, `glyph_ready`, and `runtime_ready` (already present). The attempt to install `export_ready` after installing `font` and `glyph` failed due to a "missing_processing_prerequisite," ruling out those three as sufficient.  
- The trajectory confirms that installing components in isolation (e.g., `font`, `glyph`) does not satisfy `export`'s dependencies.  

**Untested Possibilities**:  
- Other components (e.g., `layout`, `raster`, or `print`) may be required for `export_ready`.  
- A specific installation order (e.g., `runtime` → `font` → `layout` → `export`) might resolve dependencies.  

**Alternative Explanations**:  
- The failure could stem from a missing component not yet tested (e.g., `layout_ready` or `raster_ready`).  
- The `export` installation might require a combination of components not yet installed.  

**Preserved Scope**:  
- Focus on identifying dependencies for `export_ready` by testing additional components or reordering installations.  
- Avoid reusing failed steps (e.g., reinstalling `export` without addressing prerequisites).  

**Key Constraint**:  
A single failure does not rule out other dependencies; further testing is required to isolate the missing prerequisite.
</trajectory_skill>

<trajectory_skill id="CU06-R03">


### Provisional Skill: Font Installation Dependency Chain

**Observed Rule**:  
To achieve `font_ready`, the installation sequence must include `install_runtime` → `install_glyph` → `install_font`. This order was required in this case to avoid irreversible failure and successfully complete the task.

**Applicability**:  
- **Established**: The Font component depends on Runtime and Glyph being installed first in this instance. The trajectory shows that installing Font directly without prior Runtime/Glyph installation would have caused a failure (as no such attempt was made here).  
- **Untested Possibility**: Font might be installable independently in other cases if Runtime/Glyph are already present in `starting_stock` or if dependencies differ.  
- **Ruled Out**: Installing Font without Runtime or Glyph in this context would have voided the image (per instructions), but this was not tested here.  

**Alternative Explanations**:  
- Runtime could be a universal prerequisite for all components (not specific to Font).  
- Glyph might be a transient dependency for this task but not a general requirement for Font.  

**Preservation**:  
Avoid assuming universal dependencies. Reuse existing outputs (e.g., if Runtime/Glyph are already ready) to minimize calls. Submit only when `font_ready` is confirmed.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


### Provisional Skill: Font Installation Prerequisites

**Supported Rules:**
- **Font Dependency Check:** Installing `font_ready` is sufficient for the required output, but additional components (e.g., `text_ready`, `glyph_ready`) may introduce untested prerequisites. 
- **Submission Timing:** Submit immediately after achieving `font_ready` to avoid unnecessary installations that risk voiding the image. 

**Applicability:**
- If the required output is `font_ready`, install only `font_ready` and submit. Installing unrelated components (e.g., `text_ready`, `pdf_ready`) risks triggering unmet prerequisites (e.g., missing `layout_ready` or `raster_ready`).

**Unresolved Cases:**
- The exact prerequisites for components like `pdf_ready` or `text_ready` are unclear. The trajectory shows installing `text_ready` did not fail, but `pdf_ready` did, implying a dependency not explicitly documented.

**Observations:**
- Installing `font_ready` alone (Step 2) achieved the required output but was followed by unnecessary steps (Steps 3–4) that led to failure. 
- The error "missing_processing_prerequisite" during `install_pdf` confirms that some components require untested dependencies not present in the available outputs. 

**Alternative Explanations:**
- The failure during `install_pdf` could also stem from a conflict with prior installations (e.g., `text_ready` or `glyph_ready`) rather than a direct prerequisite. However, the evidence rules out that `font_ready` alone was insufficient for submission.
</trajectory_skill>

<trajectory_skill id="CU06-R05">


### Provisional Skill: Glyph Installation Dependency

**Supported Rule**:  
Installing the `Runtime` component is a prerequisite for installing the `Glyph` component. This is inferred from the trajectory where `install_runtime` was executed before `install_glyph`, enabling `glyph_ready` to be achieved without voiding the image.

**Applicability**:  
- **Observations**: The successful installation of `glyph_ready` followed `runtime_ready` being available. Attempting `install_glyph` without `runtime_ready` would likely fail (as per the rule that missing prerequisites void the image).  
- **Resource Constraints**: The trajectory used 1 work unit for `install_runtime` and 1 for `install_glyph`, leaving 9 work units unused. Submission occurred after both components were ready, aligning with the instruction to submit only when all required outputs are met.

**Unresolved Cases**:  
- **Untested Possibility**: Whether other components (e.g., `Font`, `Layout`) could be installed independently of `Runtime` in this context. The trajectory does not test this.  
- **Alternative Explanations**: The `Runtime` installation might have been coincidental rather than a strict prerequisite. However, the evidence rules out installing `Glyph` without `Runtime` in this specific case, as attempting `install_glyph` directly from the initial state (no components ready) would void the image.  

**Preserved Scope**:  
Focus on delivering `glyph_ready` with minimal calls. Reuse `runtime_ready` if available; avoid redundant installations. Do not assume dependencies beyond those directly observed here.
</trajectory_skill>

<trajectory_skill id="CU06-R06">


### Provisional Skill: Glyph Installation Prerequisites and Submission Timing

**Supported Rules:**  
1. **Glyph Installation Independence**: Installing `install_glyph` alone suffices to achieve `glyph_ready` when `runtime_ready` is already present (as in starting_stock). No other components are required for this specific target.  
2. **Submission Timing**: Once `glyph_ready` is confirmed via `inspect` or installation, immediate submission via `submit_installation` avoids unnecessary actions that may trigger untested dependencies.  

**Applicability:**  
- This applies when the required_output is strictly `glyph_ready` and no additional components are mandated.  
- The trajectory shows that installing extra components (e.g., `font`, `screen`, `text`) beyond the required output did not improve success but introduced risk.  

**Unresolved Cases:**  
- The failure during `install_print` (step 5) was due to a "missing_processing_prerequisite," but the specific missing component is not identified in the observations. This could be a dependency not listed in the tool descriptions or an interaction between installed components.  
- The evidence rules out that `glyph_ready` requires additional components beyond `runtime_ready`, as it was achieved in step 1.  

**Alternative Explanations Preserved:**  
- The `missing_processing_prerequisite` for `install_print` might involve a component not explicitly named in the available_outputs (e.g., a hidden dependency).  
- The work order’s "required_output" might have implicitly required other components, though this contradicts the explicit instruction to install "only the missing components needed for required_output."  

**Observations from Trajectory:**  
- Step 1: `install_glyph` successfully produced `glyph_ready` with no voiding.  
- Steps 2–4: Installing non-required components (`font`, `screen`, `text`) did not void the image but consumed work units and calls.  
- Step 5: `install_print` triggered irreversible failure, indicating a prerequisite not met (e.g., missing `layout_ready`, `export_ready`, or another unlisted dependency).  

**Actionable Insight:**  
Prioritize submission immediately after achieving `glyph_ready` to avoid untested dependencies from unrelated installations.
</trajectory_skill>

<trajectory_skill id="CU06-R07">


### Provisional Skill: Layout Installation Dependency Inference

**Observed Rule**:  
Installing the `layout_ready` component requires prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` in the observed sequence. The trajectory shows these components were installed incrementally before `layout_ready`, and submission succeeded only after all were present. This suggests a potential dependency chain where `layout_ready` depends on these prerequisites.

**Applicability**:  
The observed steps establish that installing `layout_ready` may require completing earlier components (`runtime`, `glyph`, `font`, `text`). However, the public instructions do not explicitly define dependencies between components, so this is inferred from the single successful trajectory. The order of installation for independent components (e.g., `glyph`, `font`, `text`) may be flexible, as they were installed sequentially without immediate failure.

**Unresolved Cases**:  
- **Untested Possibility**: Could `layout_ready` be installed without some of these prerequisites (e.g., skipping `glyph_ready` or `text_ready`)? The evidence does not rule this out, as the instructions state "install only the missing components needed for required_output."  
- **Evidence-Ruled-Out Case**: Installing `layout_ready` before `runtime_ready` would likely fail, as `runtime_ready` was installed first in this trajectory and its absence would void the image (per instructions). However, this remains untested in this instance.

**Alternative Explanations**:  
The observed sequence might reflect resource optimization (e.g., installing `runtime_ready` first to enable subsequent tools) rather than strict dependencies. The success of submission after all components were installed does not confirm causation but aligns with the hypothesis of implicit dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R08">


### Provisional Skill: Layout Installation Prerequisites and Submission Timing

**Supported Rules:**
- **Runtime Dependency:** The `layout_ready` output requires the `runtime_ready` component, which is pre-supplied in the starting stock. This is confirmed by the successful installation of `layout_ready` in step 4, after `runtime_ready` was already present.
- **Submission Timing:** Once the required output (`layout_ready`) is achieved, submission should occur immediately to avoid unnecessary installations that may trigger untested dependencies. The trajectory shows that continuing to install unrelated components (e.g., `preview`) led to a void due to a missing prerequisite, despite `layout_ready` already being satisfied.

**Applicability:**
- This skill applies to tasks where the required output is a single component (e.g., `layout_ready`) and no further dependencies are explicitly mandated. The starting stock must include prerequisites (e.g., `runtime_ready`), and submission should occur as soon as the target is ready.

**Unresolved Cases:**
- The exact missing prerequisite for the failed `install_preview` step is not specified in the observations. While the evidence rules out dependencies on already-installed components (e.g., `raster_ready` was present), alternative explanations (e.g., a hidden dependency on an uninstalled component) remain possible. A single trajectory cannot confirm or refute these without further testing.

**Preserved Alternatives:**
- If the task required additional outputs beyond `layout_ready`, the installation order and dependencies would need reevaluation. However, the current evidence does not support such a scenario.
</trajectory_skill>

<trajectory_skill id="CU06-R09">


### Provisional Skill: PDF Installation Dependency Chain

**Observed Rule**:  
To achieve `pdf_ready`, the trajectory confirms that installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` must precede `pdf_ready`. The sequence of installations in this case followed a dependency chain where each component (Runtime → Glyph → Font → Text → Layout → PDF) was installed in order, with each step contributing to the final `pdf_ready` output.

**Applicability**:  
This sequence is supported by the observed steps, which incrementally added required outputs (`runtime_ready`, `glyph_ready`, etc.) before `pdf_ready` was achieved. The successful submission after installing `pdf_ready` confirms that all prior components were prerequisites in this instance.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative installation orders (e.g., reordering `font_ready` and `layout_ready`) or skipping intermediate components (e.g., installing `pdf_ready` directly after `runtime_ready`) are not ruled out by this evidence.  
- **Evidence-Ruled-Out Cases**: Installing `pdf_ready` without first installing `layout_ready` (or other prior components) would fail here, as the trajectory shows `layout_ready` was explicitly installed before `pdf_ready`.

**Preserved Alternatives**:  
The trajectory does not confirm universal dependencies (e.g., whether `glyph_ready` is strictly required for `pdf_ready` in all cases). Other configurations might exist, but this case establishes a confirmed path.
</trajectory_skill>

<trajectory_skill id="CU06-R10">


### Provisional Skill: PDF Installation Dependency

**Supported Rule:**  
Installing the `pdf_ready` component requires the `layout_ready` component to be already installed. This is inferred from the failure of the `install_pdf` action in the trajectory, which occurred after installing `glyph_ready` and `font_ready` but without `layout_ready` in the available outputs. The system's feedback ("missing_processing_prerequisite") confirms that a prerequisite was unmet.

**Applicability:**  
This rule applies when `pdf_ready` is the target output. The trajectory demonstrates that attempting to install `pdf_ready` without first installing `layout_ready` voids the candidate image. Other components (e.g., `runtime_ready`, `font_ready`, `glyph_ready`) were present but did not satisfy the dependency chain for `pdf_ready`.

**Unresolved Cases:**  
- The exact set of prerequisites for `layout_ready` itself is not tested in this trajectory.  
- Alternative dependencies (e.g., `raster_ready` or `text_ready`) are not ruled out but remain untested.  

**Observations:**  
- Steps 1–3 installed `glyph_ready`, `font_ready`, and confirmed `runtime_ready` via inspection.  
- Step 4’s `install_pdf` failure directly links to the absence of `layout_ready` in available outputs.  
- The irreversibility of the failure underscores the need to validate prerequisites before installing `pdf_ready`.  

**Preserved Alternatives:**  
While `layout_ready` is the most likely missing prerequisite, the system’s rules do not explicitly define dependencies between components. Further testing would be required to confirm this rule universally.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


### Provisional Skill: Preview Installation Dependency Sequence

**Observed Rule**:  
Installing the `preview_ready` component requires prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `screen_ready` in that specific order, as demonstrated in trajectory CU06-R11. Each intermediate installation step contributed to the final successful submission.

**Applicability**:  
This sequence suggests potential dependencies between components, though the public instructions do not explicitly define them. The trajectory shows that installing `preview_ready` succeeded only after these prerequisites were installed, implying a possible dependency chain.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative installation orders (e.g., skipping `glyph_ready` or `font_ready`) might still succeed if dependencies are not strictly enforced. The evidence does not rule out independent installations or optional prerequisites.  
- **Ruled-Out Cases**: Installing `preview_ready` directly without first installing `runtime_ready` would likely fail, as the trajectory shows that `runtime_ready` was a prerequisite in this instance. However, this cannot be generalized as an absolute rule without further evidence.

**Preserved Alternatives**:  
The trajectory does not confirm whether components like `glyph_ready` or `font_ready` are strictly necessary for `preview_ready`, only that they were installed in this case. Other trajectories might reveal different dependency patterns.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


### Provisional Skill: Preview Installation Dependency

**Observed Conditions**:  
- Installing `preview_ready` failed with `missing_processing_prerequisite` after installing `glyph`, `font`, and `text`.  
- The system already had `runtime_ready` from the starting stock.  
- No other components (e.g., `layout`, `raster`) were installed or noted as prerequisites in the tool descriptions.  

**Supported Rules**:  
- Preview installation requires at least one untested prerequisite not explicitly listed in the tool descriptions.  
- Installing components in a sequence that does not satisfy implicit dependencies voids the image.  

**Unresolved Cases**:  
- The exact missing prerequisite (e.g., `layout_ready`, `raster_ready`, or another component) is unspecified by the evidence.  
- Alternative explanations include:  
  - A dependency on `layout_ready` (not installed).  
  - A dependency on `runtime_ready` + another untested component.  

**Applicability**:  
- Future tasks must test for implicit dependencies (e.g., install `layout` before `preview`) or confirm if `runtime_ready` alone suffices.  
- Avoid installing `preview` until all potential prerequisites are validated.  

**Preserved Inputs**:  
- `runtime_ready` is a confirmed base requirement.  
- Independent steps (e.g., `font`, `glyph`, `text`) do not guarantee `preview` readiness.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


### Provisional Skill: Print Installation Dependency Chain

**Observed Rule**:  
To achieve `print_ready`, the trajectory installed components in this sequence:  
`runtime_ready → glyph_ready → font_ready → text_ready → layout_ready → raster_ready → print_ready`.  
Each installation added a new output without voiding the image, suggesting a dependency chain where later components require prior ones.

**Applicability**:  
This sequence worked for this task, but the evidence does not confirm it is the only valid order. Independent legal installations (e.g., reordering `font_ready` and `glyph_ready`) may also succeed if dependencies are satisfied, though this was untested here.

**Unresolved Cases**:  
- **Untested Possibility**: Could `print_ready` be achieved by skipping non-critical components (e.g., `glyph_ready`)?  
- **Evidence-Ruled-Out**: Installing `print_ready` before `runtime_ready` would fail (as `runtime_ready` was installed first here, and prior installation of `print_ready` would void the image).  

**Preserved Alternatives**:  
Other dependency orders or subsets of components might work if the system accepts them, but this instance only validates the observed chain.
</trajectory_skill>

<trajectory_skill id="CU06-R14">


### Provisional Skill: Print Installation Dependency

**Observed Rule**:  
Installing the `print_ready` component requires the prior installation of the `layout_ready` component. The trajectory shows that attempting to install `print_ready` without `layout_ready` resulted in a `missing_processing_prerequisite` failure, voiding the image.

**Applicability**:  
- **Required Dependency**: The evidence establishes that `layout_ready` is a prerequisite for `print_ready` in this instance.  
- **Untested Possibilities**: Other dependencies (e.g., `raster_ready`, `export_ready`) may also be required but were not tested here.  
- **Alternative Explanations**: The failure could theoretically stem from untested prerequisites or missing resources (e.g., insufficient work units), but the explicit error message points to a missing processing step.

**Preserved Scope**:  
- Focus on installing `layout_ready` before `print_ready` for this task.  
- Avoid installing components that are already ready (e.g., `runtime_ready` was present initially).  
- Reuse completed outputs (e.g., `font_ready`, `text_ready`) if they contribute to downstream dependencies.  

**Unresolved Cases**:  
- No evidence confirms whether `layout_ready` is universally required for `print_ready` or if this was a task-specific constraint.  
- The role of uninstalled components (e.g., `raster`, `export`) in this workflow remains unexplored.
</trajectory_skill>

<trajectory_skill id="CU06-R15">


### Provisional Skill: Raster Installation Sequence

**Supported Rules:**  
- To deliver a workstation with `raster_ready`, install components in this order:  
  `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_raster`.  
- Each installation step must be executed only once, as redundant installations void the image.  
- Submission (`submit_installation`) is valid only after all required outputs (including `raster_ready`) are present in `available_outputs`.  

**Applicability:**  
This sequence was successful in the observed trajectory where `starting_stock` was empty and no prior installations existed. The order implies potential dependencies (e.g., `layout_ready` may require `text_ready` and `font_ready`), but these are inferred from the execution order, not explicitly stated rules.  

**Unresolved Cases:**  
- Untested possibilities: Alternative installation orders (e.g., reordering `install_font` and `install_glyph`) or skipping intermediate steps (e.g., installing `raster` directly after `runtime`) are not ruled out by this evidence.  
- No information is provided about resource constraints (e.g., work units) affecting this specific sequence.  

**Observations from Trajectory:**  
- All components (`runtime`, `glyph`, `font`, `text`, `layout`, `raster`) were installed sequentially without voiding the image.  
- Submission succeeded only after `raster_ready` was confirmed in `available_outputs`.  

**Preserved Alternatives:**  
Other dependencies or optimizations (e.g., parallel installations, different prerequisites) remain untested and could be valid in other scenarios.
</trajectory_skill>

<trajectory_skill id="CU06-R16">


### Provisional Skill: Raster Installation Dependency

**Supported Rules:**
- To achieve `raster_ready`, the **Raster component must be installed directly** via `install_raster`. Observations confirm that installing unrelated components (e.g., `glyph`, `font`, `text`, `layout`, `screen`) does not produce `raster_ready`.
- **Installation order matters**: The failure to install `print` (step 6) due to `missing_processing_prerequisite` suggests dependencies exist between components, but no direct evidence links this to `raster_ready`.

**Applicability:**
- The required output `raster_ready` is only fulfilled by installing `install_raster`. Prior steps in the trajectory did not attempt this, leading to task failure.
- Independent installations (e.g., `font`, `layout`) are permissible but do not contribute to the target output.

**Unresolved Cases:**
- **Untested possibility**: Does `raster` have prerequisites (e.g., `runtime_ready` or others) that were unmet? The initial state included `runtime_ready`, but `raster` was never installed.
- **Evidence rules out**: Installing non-Raster components cannot substitute for `install_raster`. The trajectory’s failure to submit after installing `screen` (step 5) confirms `raster_ready` was never achieved.

**Alternative Explanations:**
- The task might require installing `raster` after other components, but this was not tested. The failure to install `print` may indicate a separate dependency chain unrelated to `raster`.
</trajectory_skill>

<trajectory_skill id="CU06-R17">


### Provisional Skill: Screen Installation Dependency Chain

**Observed Rule**:  
In this instance, installing the `Screen` component required prior installation of `Runtime`, `Glyph`, and `Font` components. The successful installation of `screen_ready` occurred only after these three prerequisites were completed in sequence.

**Applicability**:  
The observations establish that `Runtime`, `Glyph`, and `Font` were necessary prerequisites for `Screen` in this case. The work order ended successfully after installing these components in this order, and submission was valid when `screen_ready` was achieved.

**Unresolved Cases**:  
- **Untested Possibility**: Alternative installation orders (e.g., `Font` before `Glyph`) or partial dependencies (e.g., omitting `Glyph`) might still work, but this case does not test them.  
- **Evidence-Ruled-Out Possibility**: Installing `Screen` directly without first installing `Runtime`, `Glyph`, and `Font` would have voided the image (as seen in failed episodes where missing prerequisites caused irreversible failure).  

**Preserved Alternatives**:  
The rules do not explicitly define dependencies, so other trajectories might require different prerequisites or allow reordering. This case only confirms a specific dependency chain for `Screen` in this context.
</trajectory_skill>

<trajectory_skill id="CU06-R18">


### Provisional Skill: Screen Installation Prerequisites

**Observed Conditions**:  
- The required output was `screen_ready`, and the starting stock included `runtime_ready`.  
- Installing `install_glyph` and `install_font` succeeded but did not contribute to `screen_ready`.  
- Attempting `install_pdf` failed due to a missing prerequisite, indicating that `pdf_ready` depends on unmet dependencies (not directly related to `screen_ready`).  

**Established Rules**:  
- `runtime_ready` is a prerequisite for some components but not explicitly for `screen_ready` (as `screen_ready` was not achieved despite `runtime_ready`).  
- Installing components unrelated to the required output (e.g., `pdf`) risks voiding the image if dependencies are unmet.  

**Untested Possibilities**:  
- Whether `screen_ready` requires additional prerequisites beyond `runtime_ready` (e.g., `layout_ready` or `preview_ready`).  
- Whether `install_screen` could be installed directly without intermediate steps.  

**Unresolved Cases**:  
- The dependency graph for `screen_ready` is unclear. The failure to submit suggests that `screen_ready` was never produced, but no explicit error was logged for `install_screen`.  
- The trajectory does not confirm if `install_screen` is a valid tool or if its prerequisites were unmet.  

**Actionable Insight**:  
Prioritize installing the component that directly produces the required output (`install_screen`) if no prerequisites are explicitly listed. Avoid speculative installations of unrelated components (e.g., `pdf`) that risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU06-R19">


### Provisional Skill: Text Installation Sequence

**Supported Rules**  
1. **Dependency Chain**: The trajectory shows that installing `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` in sequence successfully delivers `text_ready` without voiding the image. This implies a potential dependency chain where later components require earlier ones.  
2. **Submission Timing**: Submission via `submit_installation` is valid only when all required outputs (e.g., `text_ready`) are explicitly listed in `available_outputs`.  

**Applicability**  
- Reuse existing outputs (e.g., `runtime_ready`, `glyph_ready`) to avoid redundant installations.  
- Install only missing components for `required_output` (`text_ready` in this case).  

**Unresolved Cases**  
- **Untested Possibilities**: Alternative installation orders (e.g., skipping `glyph_ready` or `font_ready`) or concurrent installations are not ruled out by this evidence.  
- **Ruled Out**: Installing `text_ready` directly without prior `runtime_ready`, `glyph_ready`, or `font_ready` is **not confirmed** here but also **not explicitly prohibited**—this trajectory does not test such scenarios.  

**Observations**  
- The steps `install_runtime`, `install_glyph`, `install_font`, and `install_text` were executed in sequence, with each producing a new output.  
- Submission succeeded only after `text_ready` was explicitly in `available_outputs`.  

**Preserved Alternatives**  
- Independent installations (e.g., `install_runtime` and `install_text` in parallel) may be valid but were not tested here.  
- The exact dependency graph between components remains partially unresolved.
</trajectory_skill>

<trajectory_skill id="CU06-R20">


### Provisional Skill: Component Installation Prerequisites

**Supported Rules**  
- Installing a component may require prior installation of other components (not explicitly listed in tool descriptions).  
- The `install_raster` action failed due to a "missing_processing_prerequisite," indicating a dependency not satisfied by the available outputs (`font_ready`, `glyph_ready`, `runtime_ready`, `text_ready`).  

**Applicability**  
- Only the missing component for `text_ready` (the goal) was necessary. Installing unrelated components like `raster` after meeting the goal is invalid and risks voiding the image.  
- The trajectory confirms that `install_text` alone sufficed for `text_ready`, but subsequent actions (e.g., `install_raster`) triggered failure due to unmet dependencies.  

**Unresolved Cases**  
- The specific prerequisite for `install_raster` is unknown (e.g., could require `layout_ready` or another untested component).  
- No evidence rules out dependencies between `text_ready` and other components (e.g., `raster` might require `text_ready` itself).  

**Observations**  
- Steps 1–3 (installing `glyph`, `font`, `text`) succeeded, confirming these components have no prerequisites in this context.  
- Step 4 (`install_raster`) failed, establishing that at least one prerequisite for `raster` was unmet.  

**Preserved Alternatives**  
- The prerequisite for `raster` could involve a missing component (e.g., `layout`, `export`) or a resource constraint (e.g., insufficient work units).  
- The failure does not confirm that `text_ready` blocks `raster`—only that `raster` had an unmet condition at the time of installation.  

**Action Guidance**  
- Submit immediately after achieving `text_ready` (Step 3). Installing additional components risks voiding the image unless dependencies are explicitly known.
</trajectory_skill>