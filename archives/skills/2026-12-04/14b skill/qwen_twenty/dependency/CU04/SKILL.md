<trajectory_skill id="CU04-R01">


### Provisional Skill: Export Component Installation Sequence

**Observed Rule:**  
To deliver `export_ready`, install components in this order:  
`install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export` → `submit_installation`.  

**Applicability:**  
- The trajectory successfully achieved `export_ready` by installing prerequisites incrementally, consuming 7 work units and 8 calls.  
- No irreversible failures occurred, and submission succeeded when all required outputs were ready.  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative installation orders (e.g., reordering `install_font` and `install_layout`) might also work if dependencies are not strictly sequential.  
- **Evidence-Ruled-Out Case:** Installing `export_ready` directly without prior components would void the image (per instructions: "installing with a missing prerequisite" ends the order).  

**Preserved Alternatives:**  
- The trajectory does not confirm whether intermediate components (e.g., `glyph_ready`, `text_ready`) are strictly required for `export_ready` or merely coincidental.  
- Resource constraints (e.g., work units) may influence optimal ordering in other scenarios.  

**Note:** This sequence is provisional; dependencies are inferred from success in this case, not explicitly mandated by the rules.
</trajectory_skill>

<trajectory_skill id="CU04-R02">


### Provisional Skill: **Install Prerequisites Before Export**

**Supported Rules:**  
- **Export dependency:** Installing `export_ready` requires unmet prerequisites. The attempt to install `export_ready` failed with `"missing_processing_prerequisite"`, indicating a dependency not satisfied by prior steps (e.g., `layout_ready`, `runtime_ready`, or other components).  
- **Observations:** The trajectory shows that installing `export_ready` after `glyph_ready` and `screen_ready` (which were already present) did not fulfill export’s requirements. This suggests export depends on components not installed or verified in this case.  

**Applicability:**  
- Always inspect available outputs and completed operations before installing `export_ready`.  
- Avoid installing `export_ready` if prerequisites (e.g., `layout_ready`, `runtime_ready`, or others) are not confirmed.  

**Unresolved Cases:**  
- The exact prerequisites for `export_ready` are not explicitly documented in the provided context.  
- Alternative explanations (e.g., missing work units, incorrect installation order) are not ruled out but require further testing.  

**Evidence:**  
- The failed `install_export` action explicitly cited `"missing_processing_prerequisite"`.  
- Prior steps included `install_glyph` and `install_screen`, which did not satisfy export’s requirements.  

**Untested Possibility:**  
- Other components (e.g., `layout_ready`, `pdf_ready`) might satisfy export’s prerequisites if installed.  

**Actionable Insight:**  
Use `inspect` to verify prerequisites for `export_ready` before attempting installation.
</trajectory_skill>

<trajectory_skill id="CU04-R03">


### Provisional Skill: Font Installation Sequence

**Observed Rule:**  
In this instance, installing `runtime_ready` and `glyph_ready` prior to `font_ready` was part of a successful sequence for delivering a workstation with `font_ready`. The trajectory shows that installing these components in this order, followed by submission, achieved task success without voiding the image.

**Applicability:**  
This sequence may indicate a dependency chain where `runtime` and `glyph` are prerequisites for `font`. However, the evidence does not confirm this as a universal rule. The order of independent installations (e.g., `runtime` → `glyph` → `font`) was effective here, but other valid sequences (e.g., installing `font` directly if no prerequisites exist) remain untested.

**Unresolved Cases:**  
- **Untested Possibility:** The `font` component might not require `runtime` or `glyph` as prerequisites. This trajectory does not confirm or deny this.  
- **Evidence-Ruled-Out Case:** Installing `font` without first installing `runtime` or `glyph` would have failed if those were prerequisites, but this was not tested in this instance.  

**Preserved Alternatives:**  
The observed steps do not exclude the possibility of installing `font` directly if no prerequisites exist, or reordering `runtime` and `glyph` installations. Further evidence is needed to confirm dependencies.  

**Supported Rule (Provisional):**  
For tasks requiring `font_ready`, installing `runtime` and `glyph` first may be a valid approach, but this is not guaranteed to be necessary or sufficient in all cases.
</trajectory_skill>

<trajectory_skill id="CU04-R04">


### Provisional Skill: Font Installation Dependency Check

**Supported Rules:**
- **Font installation** (`install_font`) succeeds when `runtime_ready` is present (already in starting_stock). No other prerequisites are required for `font_ready` based on observed steps.
- **Submission** should occur immediately after achieving `font_ready` (Step 2), as the required output is met. Continuing with unrelated installations (e.g., `install_text`, `install_pdf`) risks voiding the image due to untested dependencies.

**Applicability:**
- If `runtime_ready` is present, install `font` directly. Submit after `font_ready` is confirmed. Avoid installing unrelated components unless they are prerequisites for the required output.

**Unresolved Cases:**
- The failure of `install_pdf` (Step 4) suggests untested dependencies for PDF, but this does not affect the Font installation task. No evidence links `font_ready` to other components beyond `runtime_ready`.

**Observations:**
- Steps 1–3 confirmed `font_ready` was achieved without conflicts. Step 4’s failure was unrelated to the Font task and stemmed from an untested prerequisite for PDF.
</trajectory_skill>

<trajectory_skill id="CU04-R05">


### Provisional Skill: Glyph Installation Sequence

**Observed Rule**:  
Installing the `Runtime` component before `Glyph` enables successful delivery of `glyph_ready` when required. This sequence was effective in this case, as installing `Runtime` first did not void the image, and subsequent installation of `Glyph` produced the target output.

**Applicability**:  
- **Supported**: The trajectory confirms that installing `Runtime` (a prerequisite for `Glyph` in this context) allows `Glyph` installation without voiding the image.  
- **Unresolved**: No explicit dependency rules are defined in the tool descriptions. The necessity of `Runtime` for `Glyph` here may be specific to this instance or supplier-locked constraints not documented in the public task context.  

**Untested Possibilities**:  
- Whether `Glyph` could be installed directly without prior `Runtime` installation (if `Runtime` is not a universal prerequisite).  
- Whether other components (e.g., `Layout`, `Raster`) might also serve as prerequisites for `Glyph` in alternative scenarios.  

**Evidence-Ruled-Out Cases**:  
- Installing `Glyph` without first installing `Runtime` in this instance would have failed, as the trajectory shows that `Glyph` installation succeeded *after* `Runtime` was installed. However, this does not universally rule out standalone `Glyph` installation in other contexts.  

**Preserved Alternatives**:  
- The order of independent legal installations (e.g., `Runtime` → `Glyph`) may be reordered if dependencies differ.  
- Submission occurred after both `runtime_ready` and `glyph_ready` were available, but the required output was only `glyph_ready`. This suggests `Runtime` might be a system-level dependency rather than a direct prerequisite for `Glyph`.  

**Note**: A single trajectory cannot establish universal dependencies. Always verify prerequisites via inspection before installation.
</trajectory_skill>

<trajectory_skill id="CU04-R06">


### Provisional Skill: Glyph Installation Prerequisites

**Observed Conditions:**  
- Installing `glyph_ready` requires `runtime_ready` (already present in starting_stock).  
- Additional installations (e.g., `screen_ready`, `font_ready`, `text_ready`) did not trigger immediate failures but were not required for the target `glyph_ready`.  
- Attempting to install `print_ready` failed due to a **missing processing prerequisite**, indicating a dependency not satisfied by the current available outputs (`glyph_ready`, `runtime_ready`, `font_ready`, `screen_ready`, `text_ready`).  

**Supported Rules:**  
- **Runtime dependency**: `glyph_ready` requires `runtime_ready` (confirmed by successful initial installation).  
- **Unnecessary installations**: Components like `screen`, `font`, and `text` can be installed independently but are not prerequisites for `glyph_ready`.  

**Unresolved Cases:**  
- **Print dependency**: The failure to install `print_ready` suggests a missing prerequisite (e.g., `layout_ready`, `raster_ready`, or another untested component). The evidence **rules out** installing `print_ready` without resolving this dependency but does **not confirm** which specific component is required.  
- **Order independence**: While `glyph_ready` was successfully installed first, the trajectory shows that other components can be installed in any order without immediate conflict (though this may not hold for all dependencies).  

**Alternative Explanations:**  
- The `print_ready` failure could stem from a missing component not yet tested (e.g., `layout` or `raster`) or a resource constraint (e.g., insufficient work units).  
- The task’s success was not dependent on `print_ready`, so its installation was unnecessary and may have been a red herring.  

**Preserved Inputs:**  
- `runtime_ready` is a critical prerequisite for `glyph_ready`.  
- Independent installations (e.g., `screen`, `font`, `text`) are permissible but not required for the target output.
</trajectory_skill>

<trajectory_skill id="CU04-R07">


### Provisional Skill: Layout Installation Sequence

**Observed Rule**:  
To achieve `layout_ready`, install components in the sequence:  
`install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout`, followed by `submit_installation`.  

**Applicability**:  
- This sequence successfully delivered `layout_ready` with no irreversible failures.  
- Each intermediate installation (`runtime_ready`, `glyph_ready`, etc.) was confirmed as available before proceeding.  
- Submission occurred only after all prerequisites for `layout_ready` were met.  

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative installation orders (e.g., reordering `install_font` and `install_glyph`) or skipping intermediate components (if dependencies are optional) are not ruled out by this evidence.  
- **Evidence-Ruled-Out Cases**: Installing `layout_ready` directly without prior `runtime_ready` (as `runtime_ready` was installed first here) is implied necessary, but this cannot be confirmed as an absolute rule from a single trajectory.  

**Preserved Alternatives**:  
- The trajectory does not test whether partial installations (e.g., skipping `install_text`) could still yield `layout_ready`.  
- The dependency graph between components (e.g., whether `layout_ready` depends on all prior steps) remains inferred but unverified.  

**Key Constraints**:  
- Installation attempts must reuse available outputs (e.g., `runtime_ready` was retained for later steps).  
- Submission requires zero work units and must occur only when `layout_ready` is explicitly available.
</trajectory_skill>

<trajectory_skill id="CU04-R08">


### Provisional Skill: Layout Installation Prerequisites

**Observed Rule:**  
Installing `layout_ready` requires prior installation of `glyph_ready`, `font_ready`, and `text_ready` in sequence, as these components were installed before `layout_ready` in the trajectory and did not trigger immediate failure. The order of independent installations (e.g., `glyph`, `font`, `text`) may be reordered but must precede `layout`.

**Untested Possibility:**  
The failure to install `export_ready` after `layout_ready` suggests a missing prerequisite (not explicitly identified in the trajectory). This could involve an untested dependency between `layout_ready` and `export_ready`, or a missing component like `raster_ready` or `runtime_ready` (though `runtime_ready` was already present).

**Evidence-Ruled-Out Case:**  
Installing a component that is already ready (e.g., reinstalling `runtime_ready`) or installing a component with unmet prerequisites (e.g., `export_ready` without its required dependencies) permanently voids the image. The trajectory confirms this via the irreversible failure when `install_export` was attempted.

**Unresolved Cases:**  
- The exact prerequisites for `export_ready` are unspecified.  
- Whether other components (e.g., `screen_ready`) interact with `layout_ready` or `export_ready` remains untested.  
- Alternative installation orders for components like `glyph`, `font`, and `text` may exist but were not validated here.  

**Preserved Explanations:**  
- `layout_ready` depends on `glyph`, `font`, and `text` being installed first.  
- `export_ready` requires unconfirmed prerequisites not met in this case.  
- Independent installations (e.g., `screen_ready`) may be performed after core dependencies are satisfied.
</trajectory_skill>

<trajectory_skill id="CU04-R09">


### Provisional Skill: PDF Installation Dependency Chain

**Observed Rule:**  
To achieve `pdf_ready`, the trajectory required sequential installation of **Runtime → Glyph → Font → Text → Layout → PDF**. Each prior component's readiness was a prerequisite for the next, inferred from the irreversible failure risk of installing components with missing prerequisites. The successful submission after installing all six components confirms this dependency chain in this instance.

**Applicability:**  
This sequence applies to this specific work order where `pdf_ready` was the target. The evidence rules out installing `pdf_ready` without first installing `layout_ready`, which itself depends on `text_ready`, `font_ready`, and `glyph_ready`, all of which require `runtime_ready`. However, this does not confirm universal dependencies—other orders or minimal subsets might work in different contexts.

**Unresolved Cases:**  
- Are all intermediate components (e.g., `glyph_ready`, `font_ready`) strictly necessary, or could `pdf_ready` be achieved with fewer steps?  
- Could `runtime_ready` be installed after other components?  
- Are there alternative paths to `pdf_ready` that bypass this chain?  

**Preserved Alternatives:**  
The trajectory does not test parallel installations or confirm that components like `preview_ready` or `export_ready` are unrelated. Future tasks should validate whether this chain is a universal rule or context-specific.
</trajectory_skill>

<trajectory_skill id="CU04-R10">


### Provisional Skill: Dependency Inference for PDF Installation

**Supported Rules:**
- Installing `pdf_ready` requires unmet prerequisites in this case. The attempt to install `install_pdf` failed with `missing_processing_prerequisite`, indicating a dependency chain not satisfied by the prior steps (glyph, screen, runtime).

**Applicability:**
- The evidence confirms that installing `pdf_ready` cannot proceed without resolving missing dependencies. The trajectory shows that even with `runtime_ready` and additional components (`glyph_ready`, `screen_ready`), the PDF installation was invalid.

**Unresolved Cases:**
- The exact prerequisites for `pdf_ready` are unspecified in the tool definitions. Alternative explanations include dependencies on uninstalled components like `layout_ready` or `export_ready`, but this cannot be confirmed from the given data.

**Observations:**
- Steps: `install_glyph` → `inspect` → `install_screen` → `install_pdf` (failed).  
- Available outputs at failure: `glyph_ready`, `runtime_ready`, `screen_ready`.  
- The failure rules out installing `pdf_ready` without addressing its prerequisites.  

**Preserved Alternatives:**
- Other components (e.g., `layout`, `export`) might be required for PDF installation, but this remains untested in this case.
</trajectory_skill>

<trajectory_skill id="CU04-R11">


### Provisional Skill: Preview Installation Independence

**Supported Rules & Observations:**  
- **Observation:** In this instance, `install_preview` succeeded after installing `runtime_ready`, `glyph_ready`, and `screen_ready`, with no irreversible failure. The task completed successfully, confirming that `preview_ready` was achievable without prior dependency conflicts.  
- **Applicability:** This suggests that `preview_ready` does not require `runtime_ready`, `glyph_ready`, or `screen_ready` as prerequisites in this case. The order of installation (Runtime → Glyph → Screen → Preview) was independent and did not trigger voiding.  

**Unresolved Cases & Alternatives:**  
- **Untested Possibility:** Preview might require other untested prerequisites (e.g., `layout_ready` or `text_ready`) in different scenarios, which were not present here.  
- **Evidence-Ruled-Out Possibility:** Installing Preview **without** prior installation of Runtime, Glyph, or Screen (as done here) does not inherently violate the rules. The trajectory confirms this path is valid for this task.  

**Preserved Explanations:**  
- The success of this trajectory does not confirm universal dependencies (e.g., "Preview always requires X"). It only establishes that, in this case, Preview could be installed independently of the listed components. Alternative dependencies or orderings remain plausible in other contexts.
</trajectory_skill>

<trajectory_skill id="CU04-R12">


### Provisional Skill: Preview Installation Prerequisite Dependency

**Observed Conditions & Rules**  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error after successfully installing `glyph_ready`, `font_ready`, and `text_ready`.  
- The initial state included `runtime_ready` (supplied).  
- No other components (e.g., `layout_ready`, `raster_ready`) were installed or observed in available_outputs prior to the failure.  

**Supported Rule**  
Preview installation requires at least one additional untested prerequisite beyond `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`. The failure indicates a dependency not satisfied by the current available_outputs.  

**Untested Possibilities**  
- Installing `layout_ready` or `raster_ready` before `preview_ready` might resolve the missing prerequisite.  
- Alternative dependencies (e.g., `print_ready`, `export_ready`) could also be required but were not tested.  

**Unresolved Cases**  
- The exact prerequisite(s) for `preview_ready` are unspecified in the provided context.  
- No evidence confirms whether installing `layout_ready` or other components would satisfy the dependency.  

**Preserved Explanations**  
- The failure could stem from a missing component, incorrect installation order, or an unlisted prerequisite. Further testing is required to isolate the specific dependency.
</trajectory_skill>

<trajectory_skill id="CU04-R13">


### Provisional Skill: Print Component Installation Sequence

**Observed Rule:**  
To install the `print_ready` component, the trajectory demonstrates that the following components must be installed in sequence:  
`install_glyph → install_font → install_text → install_layout → install_pdf → install_raster → install_print`.  

**Applicability:**  
- The observations establish that installing `print_ready` required prior installation of `glyph`, `font`, `text`, `layout`, `pdf`, and `raster` in this specific order.  
- This sequence was necessary to avoid irreversible failure, as installing `print` directly without these prerequisites would have voided the image (per instructions).  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative installation orders (e.g., skipping `glyph` or `pdf`) might still succeed if dependencies are not strictly enforced by the system.  
- **Evidence-Ruled-Out Case:** Installing `print` without first installing `raster` or `layout` is invalid in this instance, as the trajectory shows these components were prerequisites.  

**Preserved Alternatives:**  
- The system may allow dependency overrides or parallel installations in other scenarios.  
- The `runtime_ready` component was already present, but its role in enabling `print_ready` is untested here.  

**Key Constraint:**  
A single trajectory cannot confirm universal dependencies. This sequence is provisional and context-specific to this instance.
</trajectory_skill>

<trajectory_skill id="CU04-R14">


### Provisional Skill: Print Installation Prerequisites

**Observed Rule**:  
The `install_print` tool requires a prerequisite component to be installed before execution. In this case, the attempt to install `print_ready` failed with a "missing_processing_prerequisite" error, indicating a dependency was unmet.

**Applicable Context**:  
- Starting stock included `font_ready`, `glyph_ready`, and `runtime_ready`.  
- Steps installed `screen_ready`, `text_ready`, `layout_ready`, and `preview_ready` sequentially.  
- The final attempt to install `print_ready` voided the image due to an unmet prerequisite.  

**Evidence-Confirmed Outcomes**:  
- The trajectory confirms that installing `print_ready` alone is insufficient without prior installation of a dependent component.  
- The error explicitly rules out the possibility that the installed components (`font`, `glyph`, `layout`, `preview`, `runtime`, `screen`, `text`) were sufficient for `print_ready`.  

**Untested Possibilities**:  
- The missing prerequisite could be a component not installed in this trajectory (e.g., `raster_ready`, `export_ready`, or `pdf_ready`).  
- Alternative dependencies (e.g., `runtime_ready` alone or in combination with others) remain unproven.  

**Preserved Alternatives**:  
- The failure does not confirm which specific component is required for `print_ready`—only that one exists.  
- Future tasks should test installing `raster`, `export`, or `pdf` before `print` to identify the exact dependency.  

**Action Guidance**:  
Install components in an order that satisfies prerequisites for `print_ready`, reusing existing outputs where possible. Prioritize testing dependencies like `raster` or `export` if available.
</trajectory_skill>

<trajectory_skill id="CU04-R15">


### Provisional Skill: Raster Installation Dependencies

**Observed Rule**:  
To achieve `raster_ready`, the trajectory installed `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, and finally `raster_ready` in sequence. This suggests a dependency chain where `raster_ready` requires prior installation of these components. The task succeeded only after all prerequisites were met.

**Applicability**:  
- **Required Output**: `raster_ready` depends on installing `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` in the observed order.  
- **Resource Constraints**: Each installation consumed 1 work unit, and submission occurred only after all dependencies were satisfied.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not confirm whether reordering (e.g., installing `pdf` before `layout`) would work. Independent legal installations may be possible, but this case does not test them.  
- **Optional Components**: It is unclear if all listed components are strictly required or if some could be omitted (e.g., `glyph` or `font`).  

**Evidence-Ruled-Out Possibilities**:  
- Installing `raster` directly without prior installation of `runtime`, `glyph`, `font`, `text`, `layout`, or `pdf` would void the image (as seen in failed episodes).  

**Preserved Alternatives**:  
- Other dependency paths (e.g., installing `pdf` after `raster`) remain untested.  
- The necessity of components like `glyph` or `font` for `raster` is not definitively proven by this single example.  

**Action Guidance**:  
Install components in a sequence that satisfies prerequisites for `raster_ready`, prioritizing `runtime`, `glyph`, `font`, `text`, `layout`, and `pdf` first. Submit only when all required outputs are confirmed.
</trajectory_skill>

<trajectory_skill id="CU04-R16">


### Provisional Skill: Raster Installation Prerequisites

**Supported Rules:**
- Installing the **Raster** component requires **unmet prerequisites**. The trajectory shows that attempting `install_raster` after installing `glyph`, `font`, `text`, `layout`, and `screen` resulted in `candidate_void` due to a **missing_processing_prerequisite**. This confirms that **not all dependencies for Raster were satisfied** in this sequence.

**Applicability:**
- The failure during `install_raster` (step 6) establishes that **Raster cannot be installed without fulfilling its dependencies**, even if intermediate components like `layout` or `screen` are present. The exact missing prerequisite is unresolved (e.g., could be an uninstalled dependency like `export` or `runtime`, though `runtime` was already present).

**Unresolved Cases:**
- **Untested possibility**: Raster might depend on a component not installed in this trajectory (e.g., `export`, `print`, or `preview`), or on a specific installation order.  
- **Evidence rules out**: The assumption that installing `layout` and `screen` alone would satisfy Raster’s prerequisites. The failure confirms that **additional conditions** (unspecified in the data) were unmet.

**Alternative Explanations:**
- Dependencies could involve uninstalled components, resource constraints (e.g., insufficient `work_units`), or implicit ordering rules not captured by the available outputs. The trajectory does not clarify which specific prerequisite was missing.
</trajectory_skill>

<trajectory_skill id="CU04-R17">


### Provisional Skill: Screen Installation Dependency Inference

**Observed Rule**:  
In this instance, installing `runtime_ready` first, followed by `glyph_ready`, and finally `screen_ready` succeeded in delivering the required output. The sequence suggests a possible dependency chain: **Screen → Glyph → Runtime** (reverse order of installation). However, this does not confirm mandatory prerequisites, as the tools' descriptions do not explicitly define dependencies.

**Supported Applicability**:  
- Installing `runtime_ready` before `glyph_ready` and `screen_ready` is consistent with the successful outcome.  
- Submitting after all required outputs (`screen_ready`) are available aligns with the instruction to "submit when every requested output is ready."

**Unresolved Cases**:  
- **Untested Possibility**: Could `screen_ready` be installed directly if `runtime_ready` and `glyph_ready` are already present via starting_stock? (Not tested here, as starting_stock was empty.)  
- **Evidence-Ruled-Out Case**: Installing `screen_ready` without first installing `runtime_ready` or `glyph_ready` would likely fail (per the irreversible failure rule), but this was not explicitly tested in this trajectory.  

**Alternative Explanations**:  
- The observed sequence may reflect optimal resource usage (e.g., preserving work units) rather than strict dependencies.  
- Other installation orders (e.g., `runtime_ready` → `screen_ready` → `glyph_ready`) might also succeed if dependencies are not strictly enforced.  

**Preserved Inputs/Constraints**:  
- Reuse of completed outputs (`runtime_ready`, `glyph_ready`) is critical to avoid voiding the image.  
- Submission must occur only when all required outputs are ready, per the `submit_installation` tool's purpose.  

This skill emphasizes inferred sequencing from this single example while reserving judgment on universal rules.
</trajectory_skill>

<trajectory_skill id="CU04-R18">


### Provisional Skill: Screen Installation Dependency

**Supported Rule:**  
To achieve `screen_ready`, install the `Screen` component **only after** ensuring `runtime_ready` is present. The starting stock guarantees `runtime_ready`, so `install_screen` can be executed directly without prior steps.

**Applicability:**  
- **Confirmed Prerequisite:** `runtime_ready` is sufficient for `install_screen` (observed in step 3).  
- **Invalid Action:** Installing unrelated components (e.g., `install_pdf` in step 4) with unmet prerequisites voids the image. The error `missing_processing_prerequisite` confirms this.  

**Unresolved Cases:**  
- Whether `glyph_ready` (installed in step 1) is a **required** or **optional** dependency for `screen_ready` (not tested; no failure occurred when `glyph_ready` was present).  
- Whether other components (e.g., `layout_ready`, `export_ready`) are implicitly required for `screen_ready` (not tested in this trajectory).  

**Preserved Alternatives:**  
- `install_glyph` may be independent or optional.  
- Submission could occur immediately after `screen_ready` is achieved (step 3), bypassing unnecessary steps like step 4.  

**Observations:**  
- `install_screen` succeeds with `runtime_ready` alone.  
- Installing components with unmet prerequisites (e.g., `install_pdf`) is invalid and ends the order.  
- The trajectory’s failure stemmed from an extraneous action, not from the core `screen_ready` workflow.
</trajectory_skill>

<trajectory_skill id="CU04-R19">


### Provisional Skill: Text Installation Prerequisites

**Observed Rule**:  
To achieve `text_ready`, install `runtime_ready`, `glyph_ready`, and `font_ready` first, in any order, followed by `install_text`. This sequence successfully produced `text_ready` without voiding the image, as confirmed by the terminal `publication_accepted` outcome.

**Applicability**:  
- **Supported**: The trajectory shows that installing Runtime, Glyph, and Font before Text enabled Text installation. This suggests implicit dependencies between these components.  
- **Untested Possibilities**:  
  - Could `text_ready` be achieved by installing only a subset of these prerequisites (e.g., Runtime + Font)?  
  - Might alternative orders (e.g., Font → Runtime → Glyph → Text) also work?  
- **Ruled Out**:  
  - Installing `text_ready` directly without prior installation of Runtime, Glyph, and Font would void the image (per instructions), but this was not explicitly tested in this case.  

**Alternative Explanations**:  
- The observed sequence may reflect a specific supplier-locked dependency chain not documented in tool descriptions.  
- Other components (e.g., `layout_ready`, `preview_ready`) might also be prerequisites but were not required for this task.  

**Preserved Scope**:  
Focus on installing only the components explicitly needed for `text_ready`, reusing outputs where possible, and submitting once all required outputs are ready.
</trajectory_skill>

<trajectory_skill id="CU04-R20">


### Provisional Skill: Text Installation Dependency Chain

**Supported Rules:**
- To achieve `text_ready`, install `glyph_ready` and `font_ready` first, then `text_ready`.  
- Submission must occur immediately after `text_ready` is available to avoid voiding the image via unrelated installations.  

**Applicability:**
- Observed steps in the trajectory confirm that installing `install_glyph` → `install_font` → `install_text` successfully produces `text_ready` without voiding the image.  
- The failure to submit after `text_ready` was achieved led to an unnecessary and invalid `install_raster` attempt, which triggered a permanent image void due to missing prerequisites (likely `raster` depends on uninstalled components or conflicts with prior steps).  

**Unresolved Cases:**
- Dependencies between components (e.g., whether `font` or `glyph` are prerequisites for `text`) are inferred from successful installation order but not explicitly stated in the tool definitions.  
- Alternative explanations: `font` and `glyph` may be independent of `text`, but their installation order here coincidentally aligned with `text`'s requirements.  

**Preserved Explanations:**
- The trajectory confirms that `text_ready` can be achieved without installing `runtime` (already present) or other components.  
- Installing unrelated components (e.g., `raster`) after partial success risks voiding the image, as seen in the failed attempt.
</trajectory_skill>