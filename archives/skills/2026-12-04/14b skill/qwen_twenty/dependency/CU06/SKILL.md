<trajectory_skill id="CU06-R01">


### Provisional Skill: Component Installation Sequence for Export Readiness

**Observed Rule**:  
To achieve `export_ready`, installing the sequence **Runtime → Glyph → Font → Text → Layout → PDF → Export** is effective. Each installation added the corresponding output to `available_outputs` without voiding the image, and submission succeeded after all prerequisites were met.

**Applicability**:  
This sequence was successful in this instance, where the required output was `export_ready`. The trajectory suggests that intermediate components (Glyph, Font, Text, etc.) may be prerequisites for Export, though dependencies are not explicitly defined in the tool descriptions.

**Unresolved Cases**:  
- **Untested Possibilities**:  
  - Could `export_ready` be achieved by skipping some components (e.g., skipping PDF or Layout)?  
  - Could a different order (e.g., installing PDF before Runtime) also succeed?  
- **Ruled Out by Evidence**:  
  - Installing `export_ready` before its apparent prerequisites (e.g., without prior installation of Runtime, Glyph, etc.) would void the image (as seen in failed episodes where invalid dependencies are attempted). This case did not test such scenarios, but the successful sequence implies dependencies exist.

**Preserved Alternatives**:  
Other installation orders or subsets of components might work if dependencies differ. The observed sequence is one valid path, not a universal rule.
</trajectory_skill>

<trajectory_skill id="CU06-R02">


### Provisional Skill: Export Installation Prerequisites

**Observed Conditions**:  
- Installing `export_ready` failed after successfully installing `glyph_ready` and `font_ready`, alongside existing `runtime_ready`.  
- The error `missing_processing_prerequisite` indicates a dependency for `export_ready` was unmet despite these components being present.  

**Supported Rules**:  
1. **Dependency Inference**: `export_ready` requires more than `font_ready`, `glyph_ready`, and `runtime_ready` (as their presence did not suffice).  
2. **Installation Order**: Independent installations (e.g., `font` and `glyph`) may not resolve prerequisites for `export` if other dependencies exist.  

**Untested Possibilities**:  
- A missing component (e.g., `layout_ready`, `print_ready`) or a specific installation sequence (e.g., `font` before `glyph`) could resolve the prerequisite.  
- `runtime_ready` alone might not satisfy `export`'s dependencies, requiring additional components.  

**Unresolved Cases**:  
- The exact prerequisites for `export_ready` are not explicitly defined in the tool descriptions.  
- Alternative explanations (e.g., a hidden dependency on `screen_ready` or a resource constraint) remain plausible.  

**Action Guidance**:  
Test installing components like `layout` or `print` before `export`, or verify if reordering `font`/`glyph` installations affects outcomes. Avoid redundant attempts to install `export` without addressing the unmet prerequisite.
</trajectory_skill>

<trajectory_skill id="CU06-R03">


### Provisional Skill: Font Installation Dependency Chain

**Observed Rule:**  
To achieve `font_ready`, the components `runtime_ready` and `glyph_ready` must be installed first, in sequence. This was inferred from the successful trajectory where `install_runtime` → `install_glyph` → `install_font` completed the task without voiding the image.

**Applicability:**  
This sequence applies when the starting image has no pre-existing components and the target is `font_ready`. The steps reused outputs (`runtime_ready`, `glyph_ready`) as prerequisites for subsequent installations.

**Unresolved Cases:**  
- **Untested Possibility:** Could `font_ready` be achieved by installing only `runtime_ready` (skipping `glyph_ready`)? The evidence does not rule this out.  
- **Ruled-Out Possibility:** Installing `font_ready` directly without first installing `runtime_ready` and `glyph_ready` would void the image (as seen in this case, where prior steps were required).  

**Alternative Explanations Preserved:**  
Dependencies may vary across instances (e.g., `glyph_ready` might not always be required). This rule is provisional and scoped to the observed trajectory.
</trajectory_skill>

<trajectory_skill id="CU06-R04">


### Provisional Skill: Font and Prerequisite Dependencies

**Observed Rules & Applicability**  
- **Font Installation Success**: Installing `install_font` successfully produced `font_ready` when `runtime_ready` was already present (from starting_stock). This implies `runtime_ready` is a prerequisite for `font_ready`.  
- **PDF Installation Failure**: Attempting `install_pdf` after `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready` caused irreversible failure (`candidate_void`). This confirms that `install_pdf` has a **missing prerequisite** not satisfied by the current available outputs.  

**Unresolved Cases**  
- The exact prerequisite for `install_pdf` remains **untested**. While `runtime_ready` and `font_ready` were present, other dependencies (e.g., `layout_ready`, `export_ready`, or another component) might be required but were not installed.  
- The trajectory does not confirm whether `install_pdf` could succeed if its prerequisite(s) were met.  

**Alternative Explanations**  
- The failure could stem from a missing component (e.g., `layout_ready`) or a dependency on an uninstalled tool (e.g., `install_export`).  
- The evidence **rules out** installing `pdf_ready` without addressing its unmet prerequisite(s).  

**Preserved Inputs & Scope**  
- Focus on delivering `font_ready` (achieved) and avoid installing components with unresolved dependencies (e.g., `pdf`).  
- Reuse `runtime_ready` as a foundational prerequisite for other installations.  

**Key Takeaway**  
A single failed attempt (e.g., `install_pdf`) does not establish a universal rule. Always verify prerequisites for dependent components before installation.
</trajectory_skill>

<trajectory_skill id="CU06-R05">


### Provisional Skill: Glyph Installation Workflow

**Supported Rule:**  
To deliver `glyph_ready`, installing the `install_glyph` tool directly is sufficient when no prerequisites are explicitly required. The trajectory confirms that installing `glyph_ready` alone achieves the task goal, as evidenced by the successful submission after `install_glyph` was executed.

**Applicability:**  
- **Observations:** The trajectory shows that `install_glyph` was the final step before submission, and the outcome was accepted. No errors or voiding occurred, confirming that `glyph_ready` was the only required output.  
- **Resource Use:** The example included an unnecessary `install_runtime` step, which did not impact success but increased call count. Minimal steps would bypass non-essential installations.  

**Unresolved Cases:**  
- **Untested Possibility:** Are other components (e.g., `runtime_ready`) prerequisites for `glyph_ready`? The evidence does not confirm this, as the task succeeded without them.  
- **Evidence-Ruled-Out Possibility:** Installing a component that is already ready (e.g., re-installing `glyph_ready`) would void the image, but this was not attempted here.  

**Alternative Explanations:**  
- The `install_runtime` step in the example may have been a redundant action, possibly due to misinterpreted dependencies. The success of the task confirms that `glyph_ready` can be achieved without it.  
- The order of installation (e.g., `install_runtime` first) does not affect the validity of `install_glyph` when no dependencies are defined.  

**Conclusion:**  
Install only the component directly producing the required output (`glyph_ready`) to minimize calls. Avoid non-essential installations unless dependencies are explicitly defined.
</trajectory_skill>

<trajectory_skill id="CU06-R06">


### Provisional Skill: Glyph Installation Dependency Management

**Supported Rules:**
- **Glyph installation** is a valid first step when `runtime_ready` is pre-supplied, as it directly satisfies the `glyph_ready` required output.
- **Sequential installation** of non-conflicting components (e.g., `font`, `screen`, `text`) is permissible if they do not depend on unmet prerequisites.
- **Installation failure** on `install_print` indicates a **missing prerequisite** not explicitly listed in the tool descriptions, likely related to uninstalled or unordered dependencies (e.g., `layout`, `raster`, or `export` components).

**Applicability:**
- The trajectory confirms that installing `glyph` alone fulfills the task goal, but additional components like `print` require untested dependencies. The failure at step 5 rules out installing `print` without resolving its prerequisites, though the exact dependencies remain unspecified.

**Unresolved Cases:**
- Alternative explanations for the `print` failure include missing components (e.g., `layout_ready`), insufficient work units, or an invalid installation order. The evidence does not confirm which specific prerequisite was unmet. 

**Observations:**
- Steps 1–4 successfully added `glyph`, `font`, `screen`, and `text` without voiding the image.
- Step 5’s `install_print` attempt triggered irreversible failure, indicating a dependency not satisfied by the current `available_outputs` (`font_ready`, `glyph_ready`, `runtime_ready`, `screen_ready`, `text_ready`). 

**Conclusion:**
Install `glyph` first when `runtime_ready` is pre-supplied. Avoid installing components with unverified prerequisites (e.g., `print`) until dependencies are explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="CU06-R07">


### Provisional Skill: Layout Installation Dependency Pattern

**Observed Rule**:  
In this instance, installing the `layout_ready` component required prior installation of `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready`. The successful delivery of `layout_ready` occurred only after these components were sequentially installed, suggesting a potential dependency chain for Layout.

**Applicability**:  
The observations establish that in this case, installing `layout_ready` was contingent on first installing `runtime`, `glyph`, `font`, and `text`. This sequence avoided irreversible failure and allowed submission. However, the public task context does not explicitly define dependencies between components, so this pattern is inferred from the trajectory, not from stated rules.

**Unresolved Cases**:  
- **Untested Possibility**: Layout might be installable without these prerequisites in other scenarios (e.g., if starting_stock included some of these components).  
- **Evidence-Ruled-Out Case**: Installing `layout_ready` directly without first installing `runtime_ready` (or other components) would have failed here, as the trajectory shows no such attempt.  

**Alternative Explanations**:  
The observed sequence could reflect coincidental ordering rather than strict dependencies. For example, `runtime_ready` might be a universal prerequisite for all components, or the order might have been arbitrary. Further evidence is needed to confirm whether these components are true prerequisites for Layout.  

**Preserved Constraints**:  
- Reuse of completed outputs (e.g., `runtime_ready` was reused in later steps).  
- Submission only occurred after all required outputs were confirmed.  
- Work units and calls were minimized per instructions.
</trajectory_skill>

<trajectory_skill id="CU06-R08">


### Provisional Skill: Dependency Inference for Preview Installation

**Supported Rules:**  
- Installing **Preview** requires unmet prerequisites. Observations show that attempting `install_preview` triggered a `missing_processing_prerequisite` error, voiding the image. This implies Preview depends on components not present in the available outputs (e.g., `export_ready`, `runtime_ready` alone is insufficient).  
- **Layout** installation succeeded without dependencies beyond `runtime_ready`, which was already in `starting_stock`.  

**Applicability:**  
- If `preview_ready` is required, ensure all prerequisites (e.g., `export_ready`, `layout_ready`, or other unlisted dependencies) are installed first.  
- Avoid installing non-required components (e.g., Preview) if they introduce untested dependencies.  

**Unresolved Cases:**  
- The exact prerequisites for `install_preview` are unspecified in the tool descriptions. The failure could stem from missing components like `export_ready` or others not yet tested.  
- The trajectory’s `layout_ready` was achieved successfully, but the order continued unnecessarily, risking errors.  

**Alternative Explanations:**  
- The task only required `layout_ready`, so submission after step 4 would have succeeded. The attempt to install `preview` was unrelated to the goal and introduced an untested dependency.  
- Other components (e.g., `export`, `print`) might also have hidden prerequisites not revealed here.  

**Observations Cited:**  
- Step 6: `install_preview` failed with `missing_processing_prerequisite` despite `layout_ready` being present.  
- Earlier steps confirmed `runtime_ready`, `glyph_ready`, `font_ready`, and `text_ready` were sufficient for `layout_ready`.
</trajectory_skill>

<trajectory_skill id="CU06-R09">


### Provisional Skill: PDF Installation Dependency Chain

**Observed Rule:**  
To achieve `pdf_ready`, the trajectory required sequential installation of prerequisites: `runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready`. Each component installation incremented available outputs without voiding the image, suggesting a dependency chain where later components require prior ones.

**Applicability:**  
This sequence aligns with the instruction to "install only the missing components needed for required_output." The successful submission after installing `pdf_ready` confirms that all intermediate components (runtime, glyph, font, text, layout) were necessary for the final output.

**Unresolved Cases:**  
- **Untested Possibility:** Could `pdf_ready` be achieved by skipping non-critical components (e.g., `glyph_ready` or `text_ready`)? The evidence does not rule this out, as alternative dependency paths were not explored.  
- **Ruled Out:** Installing a component already present (e.g., re-installing `runtime_ready`) would void the image, but this was avoided in the trajectory.  

**Preserved Alternatives:**  
Independent installations (e.g., `install_preview` or `install_export`) were not tested here, so their compatibility with the PDF workflow remains unknown.  

**Goal Scope:**  
Focus on minimal calls to install dependencies in the observed order, reusing outputs to avoid redundant steps. Submission should occur only when `pdf_ready` is confirmed.
</trajectory_skill>

<trajectory_skill id="CU06-R10">


### Provisional Skill: PDF Installation Dependency Inference

**Supported Rules & Observations:**
- **Prerequisite Dependency:** The trajectory establishes that installing `install_pdf` failed due to a "missing_processing_prerequisite." This indicates that `pdf_ready` depends on components not yet installed or available in the initial `starting_stock` (which only included `runtime_ready`).  
- **Available Outputs at Failure:** At the time of the failed `install_pdf` attempt, the available outputs were `font_ready`, `glyph_ready`, and `runtime_ready`. This rules out that the failure was caused by missing `font_ready` or `glyph_ready`, as both were present.  
- **Unresolved Dependency:** The evidence does not confirm whether `pdf_ready` requires additional components (e.g., `layout_ready`, `export_ready`, or others) or a specific installation order beyond `font_ready` and `glyph_ready`.  

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out:** The failure confirms that `pdf_ready` cannot be achieved by installing only `font`, `glyph`, and `runtime` (as attempted in this trajectory).  
- **Untested:** Whether `pdf_ready` requires additional components (e.g., `layout`, `export`, or `raster`) or a different installation sequence remains unconfirmed.  

**Actionable Insight:**  
To satisfy `pdf_ready`, install components beyond `font` and `glyph` (e.g., `layout` or `export`) if they are prerequisites, based on the failure to install `pdf` directly after `font` and `glyph`. Preserve alternative dependencies until further evidence is available.
</trajectory_skill>

<trajectory_skill id="CU06-R11">


### Provisional Skill: Preview Installation Sequence

**Supported Rules & Observations**  
- **Required Output**: `preview_ready` depends on installing `runtime_ready`, `glyph_ready`, `font_ready`, `screen_ready`, and `preview_ready` in sequence.  
- **Applicability**: In this case, installing `Runtime`, `Glyph`, `Font`, `Screen`, and `Preview` in order succeeded. No prior outputs were available, so all components were installed from scratch.  
- **Resource Constraints**: Each installation consumed 1 work unit, and submission ended the order after all required outputs were ready.  

**Unresolved Cases**  
- **Untested Possibility**: Could `preview_ready` be achieved with fewer components (e.g., skipping `glyph_ready` or `font_ready`)? The evidence does not rule this out.  
- **Alternative Explanations**: Dependencies between components (e.g., `runtime_ready` as a prerequisite for others) are inferred but not explicitly documented in the tool definitions.  

**Key Inference**  
This trajectory suggests a possible dependency chain for `preview_ready`, but the lack of explicit rules means alternative paths or minimal installations cannot be excluded. Future tasks should test whether intermediate components like `glyph_ready` or `font_ready` are strictly required.
</trajectory_skill>

<trajectory_skill id="CU06-R12">


### Provisional Skill: Preview Installation Prerequisites

**Observed Conditions:**  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error after successfully installing `glyph_ready`, `font_ready`, and `text_ready` alongside the pre-existing `runtime_ready`.  
- The system did not void the image until the failed `install_preview` attempt, indicating prior steps were valid.  

**Established Rules:**  
- `preview_ready` requires dependencies beyond `runtime_ready`, `font_ready`, `glyph_ready`, and `text_ready`. The exact missing prerequisite is unresolved but not among the installed components.  
- Installing a component with unmet prerequisites voids the image irreversibly.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled out:** The prerequisites for `preview_ready` are not satisfied by the installed components (`font`, `glyph`, `text`, `runtime`).  
- **Untested:** Whether `layout_ready`, `raster_ready`, or another component is required for `preview_ready`.  

**Alternative Explanations Preserved:**  
- The dependency chain for `preview_ready` may involve an uninstalled component (e.g., `layout` or `screen`).  
- The order of installation might matter if prerequisites are sequential.  

**Applicability:**  
This skill applies to tasks requiring `preview_ready`, emphasizing the need to identify and install unresolved dependencies before attempting `install_preview`.
</trajectory_skill>

<trajectory_skill id="CU06-R13">


### Provisional Skill: Print Installation Dependency Pattern

**Observed Rule**:  
The trajectory shows that installing the Print component (`install_print`) succeeded after installing Runtime, Glyph, Font, Text, Layout, and Raster components. This implies that **Print's prerequisites were satisfied by the time of its installation**, though the exact dependencies are not explicitly defined in the tool descriptions.

**Applicability**:  
- **Supported**: In this instance, Print was installed successfully after other components, suggesting that its prerequisites (if any) were met through prior installations.  
- **Unresolved**: The trajectory does not confirm whether these prior installations were *required* for Print or merely coincidental. No explicit dependency rules are provided in the tool descriptions.  

**Untested Possibilities vs. Ruled-Out Cases**:  
- **Ruled Out**: Installing Print without meeting its prerequisites would void the image (per instructions). Since the installation succeeded here, **this trajectory confirms that prerequisites were met** (e.g., via prior steps).  
- **Untested**: Whether Print could be installed independently (e.g., without installing Runtime or Raster) remains unproven. The evidence does not exclude such a scenario.  

**Alternative Explanations**:  
- The observed sequence may reflect a conventional order, but the system allows reordering of independent installations.  
- The prerequisites for Print might be implicitly satisfied by the base image or other components not tracked in this trajectory.  

**Preserved Inputs/Operations**:  
- Reuse of completed outputs (e.g., `runtime_ready` after `install_runtime`).  
- Submission only after `print_ready` was confirmed.  

**Goal Scope**:  
This skill focuses on ensuring Print's prerequisites are met before installation, leveraging the observed success in this case while preserving ambiguity about specific dependencies.
</trajectory_skill>

<trajectory_skill id="CU06-R14">


### Provisional Skill: Print Installation Prerequisites

**Observed Conditions**:  
- Installing `print_ready` failed with a "missing_processing_prerequisite" error after installing `glyph`, `font`, `screen`, `text`, and `runtime_ready` (from starting stock).  
- The failure was irreversible, ending the work order.  

**Supported Rules**:  
- `print_ready` requires prerequisites beyond `glyph`, `font`, `screen`, `text`, and `runtime_ready`.  
- Installing a component with unmet dependencies voids the image and ends the order.  

**Untested Possibilities**:  
- The missing prerequisite could be a component not installed in this trajectory (e.g., `layout`, `raster`, or `export`).  
- Alternative dependencies may exist that were not tested here.  

**Unresolved Cases**:  
- No evidence confirms whether `layout_ready` or `raster_ready` (or another component) is required for `print_ready`.  
- A single failed attempt cannot establish definitive dependency rules; further testing is needed.  

**Preserved Explanations**:  
- The failure rules out the current set of installed components as sufficient for `print_ready`.  
- Independent installations (e.g., `layout`, `raster`) may need to be tested in future tasks.
</trajectory_skill>

<trajectory_skill id="CU06-R15">


### Provisional Skill: Raster Installation Dependency Chain

**Supported Rules:**
- To deliver `raster_ready`, the trajectory demonstrates a sequential installation of prerequisites: **Runtime → Glyph → Font → Text → Layout → Raster**. Each step added the corresponding output to `available_outputs` without voiding the image, suggesting these components may be interdependent.
- **Submission** occurs only after all required outputs (including `raster_ready`) are confirmed in `available_outputs`.

**Applicability:**
- This sequence worked for this task, but the evidence does not confirm it as a universal rule. The instructions allow reordering of "independent legal installations," implying alternative paths may exist.

**Unresolved Cases:**
- **Untested Possibility:** Could `raster_ready` be achieved with fewer components or a different order (e.g., skipping `text_ready` or `layout_ready`)? The evidence does not rule this out.
- **Ruled Out:** Installing `raster_ready` without first installing `runtime_ready` (as seen in this trajectory) would likely fail, as `runtime_ready` was a prerequisite here. However, this is inferred from this single case and not definitively proven.

**Preserved Alternatives:**
- The dependency chain may vary depending on the work order's hidden constraints or supplier-specific rules not observed here.
</trajectory_skill>

<trajectory_skill id="CU06-R16">


### Provisional Skill: Raster Installation Prerequisites

**Supported Rules:**
- **Raster Dependency Isolation:** The trajectory shows that installing `raster_ready` was not attempted, and the required output was never achieved. This suggests that the `raster` component may require direct installation or specific prerequisites not addressed in the steps (e.g., missing dependencies like `raster` itself or its dependencies). 
- **Prerequisite Validation:** Installing `print` failed due to a "missing_processing_prerequisite," indicating that components like `print` depend on unmet conditions (possibly earlier components not installed or incorrect order). However, this does not directly apply to `raster`.

**Applicability:**
- **Untested Possibility:** Installing `install_raster` directly may fulfill the required output `raster_ready` without the detour of installing unrelated components (e.g., `glyph`, `font`, `text`). 
- **Evidence-Ruled-Out Case:** The attempt to install `print` confirms that installing components without their prerequisites is invalid, but this does not negate the need to test `raster` installation independently.

**Unresolved Cases:**
- The exact dependencies for `raster_ready` are unclear. The trajectory does not confirm whether `raster` depends on other components (e.g., `runtime_ready` alone may be insufficient). 
- Alternative explanations exist: The failure to achieve `raster_ready` could stem from untested dependencies or an unexecuted `install_raster` step. 

**Preserved Inputs/Operations:**
- Reuse `runtime_ready` from starting_stock. 
- Independent installations (e.g., `install_raster`) may be reordered, but dependencies must be validated. 

**Goal Scope:** Focus on installing `raster` directly if prerequisites are satisfied, avoiding unnecessary steps that do not contribute to the target output.
</trajectory_skill>

<trajectory_skill id="CU06-R17">


### Provisional Skill: Screen Installation Sequence

**Observed Rule**:  
To achieve `screen_ready`, installing `runtime_ready`, `glyph_ready`, and `font_ready` prior to `screen_ready` is a viable path. The trajectory shows these components were installed in sequence (Runtime → Glyph → Font → Screen), with submission succeeding after all prerequisites were met.

**Applicability**:  
This sequence aligns with the instruction to "install only the missing components needed for required_output." The order here may reflect implicit dependencies (e.g., `runtime_ready` as a foundational layer), but the public context does not explicitly define such dependencies. Independent installations (e.g., reordering `glyph` and `font`) remain permissible unless ruled out by failure.

**Unresolved Cases**:  
- **Untested Possibilities**: Alternative sequences (e.g., installing `font` before `glyph`) or skipping non-critical components (if they exist) are not confirmed.  
- **Evidence-Ruled-Out Cases**: None. The trajectory does not indicate failures from missing prerequisites, so dependencies remain provisional.  

**Preserved Alternatives**:  
Other installation orders or subsets of components might succeed if dependencies are not strictly enforced. A single successful example cannot establish mandatory rules.
</trajectory_skill>

<trajectory_skill id="CU06-R18">


### Provisional Skill: Screen Installation Dependency

**Supported Rules:**
- The `screen_ready` output **requires direct installation** of the Screen component via `install_screen`. No other component (e.g., Font, Glyph, PDF) installation contributes to `screen_ready`.
- Installing components with unmet prerequisites (e.g., `install_pdf` in this case) **voids the image** and ends the order, regardless of the target output.

**Applicability:**
- Observed steps confirm that installing unrelated components (Glyph, Font) does not progress toward `screen_ready`.
- The failure of `install_pdf` demonstrates that prerequisites for any component must be satisfied before installation, but this does not imply dependencies between unrelated components.

**Unresolved Cases:**
- Whether `install_screen` itself has prerequisites (e.g., requiring `runtime_ready` or others) is untested in this trajectory. The starting stock included `runtime_ready`, but no attempt was made to install Screen.

**Preserved Alternatives:**
- The possibility that `screen_ready` might depend on other components (e.g., `runtime_ready`) remains unresolved, as `install_screen` was never attempted.
</trajectory_skill>

<trajectory_skill id="CU06-R19">


### Provisional Skill: Text Installation Dependency Chain

**Observed Rule:**  
To achieve `text_ready`, the components `runtime_ready`, `glyph_ready`, and `font_ready` must be installed in sequence prior to installing `text_ready`. This was confirmed by the successful trajectory where installing `install_runtime` → `install_glyph` → `install_font` → `install_text` fulfilled the required output without voiding the image.

**Applicability:**  
This sequence applies when starting from an image with no pre-existing outputs (`starting_stock` empty) and targeting `text_ready`. The order of installation may be critical, as installing `text_ready` directly without prior components would void the image (per the irreversible failure rule).

**Unresolved Cases:**  
- **Untested Possibility:** Could `text_ready` be installed with fewer prerequisites (e.g., skipping `glyph_ready` or `font_ready`)? The evidence does not rule this out.  
- **Alternative Explanations:** Dependencies might be implicit (e.g., `runtime_ready` is a base requirement for all components, but `glyph_ready` and `font_ready` are specific to `text_ready`). The public task context does not explicitly define these relationships.  

**Preserved Inputs/Operations:**  
- Reuse of `runtime_ready` as a foundational component.  
- Independent installation order of non-conflicting components (e.g., `install_glyph` and `install_font` could theoretically be reordered).  

**Goal Scope:**  
Focus on minimal calls to install only components necessary for `text_ready`, avoiding redundant installations. Submission occurs once `text_ready` is confirmed in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="CU06-R20">


### Provisional Skill: **Install Required Dependencies in Sequence and Submit Immediately Upon Completion**

#### **Observed Conditions**  
- The required output `text_ready` depends on prior installations of `glyph_ready` and `font_ready` (as evidenced by the successful installation sequence: `install_glyph` → `install_font` → `install_text`).  
- Installing `install_raster` failed due to a **missing processing prerequisite**, indicating that `raster_ready` requires unmet dependencies (not explicitly listed in the task rules).  
- The work order ended prematurely because the user attempted to install an unnecessary component (`raster`) after achieving the goal, violating the principle of minimizing calls.  

#### **Supported Rules**  
1. **Install only components necessary for the required output**:  
   - `text_ready` does not require `raster_ready` (as per the task’s `starting_stock` and successful steps).  
   - Installing extraneous components risks voiding the image due to unmet prerequisites.  

2. **Submit immediately when the required output is achieved**:  
   - After `install_text` produced `text_ready` (Step 3), the user should have submitted via `submit_installation` to end the order.  
   - Delaying submission led to an invalid action (`install_raster`) that voided the image.  

#### **Untested Possibilities**  
- **Alternative dependency chains**: The rules do not explicitly state whether `text_ready` depends on `runtime_ready` (already present) or other components. However, the observed sequence suggests `glyph` and `font` are prerequisites for `text`.  
- **Prerequisite for `raster`**: The failure to install `raster` could be due to missing dependencies (e.g., `layout_ready` or `export_ready`), but this remains untested in this case.  

#### **Unresolved Cases**  
- The exact prerequisites for components like `raster` or `layout` are not specified in the public task context.  
- Whether `runtime_ready` is a prerequisite for other components (e.g., `text`) is inferred from the observed sequence but not explicitly confirmed by the rules.  

**Preserved Alternative Explanations**:  
- The failure to submit after `text_ready` might have been due to a misunderstanding of the submission trigger (i.e., not recognizing that all required outputs were met).  
- The `missing_processing_prerequisite` error for `raster` could also stem from a missing resource (e.g., `work_units`) rather than a dependency, though this is unlikely given the remaining `work_units` at Step 4.
</trajectory_skill>