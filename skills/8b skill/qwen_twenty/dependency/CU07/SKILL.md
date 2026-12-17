<trajectory_skill id="CU07-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
- **Dependency Chain:** Installing components in the order `glyph → font → text → layout → raster → pdf → export` ensures all prerequisites for `export_ready` are met. This sequence aligns with the observed trajectory where each step added a new output to `available_outputs`, culminating in `export_ready` being installed last.  
- **Prerequisite Fulfillment:** The required output `export_ready` depends on intermediate components (e.g., `text_ready`, `layout_ready`) being installed first, as their absence would void the image (per the "single-use" rule).  

**Applicability:**  
- This sequence is valid for the specific case where `export_ready` is the target, and the starting stock includes `runtime_ready`.  
- The order may reflect hidden dependencies (e.g., `export` requiring `pdf` or `layout` for functionality), though the problem statement does not explicitly define these relationships.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory installs six components beyond `export`, but the required output only necessitates `export_ready`. Other workflows might achieve success by installing fewer components (e.g., skipping `font` or `raster`), though this case does not test such possibilities.  
- **Generalization:** This sequence cannot be universally applied (e.g., to workflows requiring `print_ready` or `preview_ready`). The observed example only validates this path for the specific task.  

**Evidence-Ruled Out:**  
- Installing `export` without prior components (e.g., skipping `text` or `layout`) would void the image, as seen in the "single-use" rule. The trajectory’s success confirms that the full sequence is necessary here.  

**Preserved Alternatives:**  
- The system might allow parallel or reordered installations of independent components (e.g., `install_preview` alongside `install_raster`), but this case does not test such scenarios.  
- The `runtime_ready` starting stock may or may not be a prerequisite for `export_ready`; the trajectory assumes it is already present, but this is not explicitly validated.  

**Conclusion:**  
The observed trajectory supports the sequence of installing intermediate components before `export_ready`, but this is a provisional rule applicable only to the given task. Other workflows or dependencies remain untested.
</trajectory_skill>

<trajectory_skill id="CU07-R02">


### Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `export_ready` requires prerequisite components not explicitly listed in starting_stock or earlier steps.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, ending the order.  
- **Reordering Flexibility:** Independent installations (e.g., `font_ready`, `text_ready`) can be performed before critical dependencies.  

**Observations:**  
- The trajectory failed when attempting `install_export` due to a `missing_processing_prerequisite` error.  
- Starting_stock included `glyph_ready` and `runtime_ready`, but `export_ready` required additional components (e.g., `layout_ready`, `pdf_ready`, or others) not installed.  
- `font_ready` and `text_ready` were installed, but these are unrelated to export dependencies.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `export_ready` remain unidentified. Possible candidates include `layout_ready`, `pdf_ready`, or `raster_ready`, but this requires further testing.  
- The failure does not confirm or deny whether `layout` or `pdf` components are strictly required, as the error could stem from any unmet dependency.  

**Action Guidance:**  
- Prioritize installing suspected prerequisites (e.g., `layout`, `pdf`, or `raster`) before attempting `install_export`.  
- Use `inspect` to verify available_outputs and ensure all dependencies are met before proceeding.  
- Avoid installing `export` prematurely without confirming prerequisite completeness.  

**Note:** This skill does not establish an "always" rule. The failure in this case rules out the possibility of installing `export_ready` without prerequisites, but alternative dependencies may exist in other scenarios.
</trajectory_skill>

<trajectory_skill id="CU07-R03">


### Provisional Skill:  
**Component Installation Order for Font Readiness**  
- **Supported Rule**: Installing `runtime`, `glyph`, and `font` in sequence (as observed) satisfies the `font_ready` requirement, with no prerequisites explicitly stated in the task.  
- **Applicability**: Valid for work orders requiring `font_ready` where `runtime` and `glyph` are unlocked components.  
- **Unresolved Cases**:  
  - **Untested Possibility**: Alternative installation orders (e.g., `glyph` → `runtime` → `font`) may also work, as dependencies are not explicitly defined in the task.  
  - **Evidence Rules Out**: Installing `font` without prior `runtime` or `glyph` would fail, as the trajectory voids the image if prerequisites are missing.  

**Observations**:  
- The trajectory confirms that installing `runtime`, `glyph`, and `font` sequentially produces `font_ready` without voiding the image.  
- The submission succeeds only after all three components are installed, implying implicit dependencies not explicitly stated in the task.  
- No other sequences are tested, so alternative dependencies (e.g., `layout` → `font`) remain unverified.  

**Preserved Alternatives**:  
- The task does not specify whether `runtime` or `glyph` are prerequisites for `font`, leaving room for other valid sequences.  
- The success of this sequence does not preclude other valid paths, as the rules do not enforce strict dependency hierarchies.
</trajectory_skill>

<trajectory_skill id="CU07-R04">


### Skill: Font Installation Dependency and Prerequisite Validation  
**Supported Rules:**  
1. **Install Font** requires prior installation of **Glyph** and **Runtime** (since `glyph_ready` and `runtime_ready` were available before `font_ready`).  
2. **Independent installations** (e.g., `text_ready`) can proceed parallel to Font installation.  
3. **Failure in later steps** (e.g., `install_pdf`) does not invalidate prior successful installations (e.g., `font_ready`).  

**Applicability:**  
- Use this skill when the target output is `font_ready`, and the starting stock includes `runtime_ready`.  
- Reorder installations of `install_glyph` and `install_font` to ensure prerequisites are met.  

**Unresolved Cases:**  
- The failure of `install_pdf` (due to "missing_processing_prerequisite") may stem from untested dependencies (e.g., `layout_ready` or `export_ready`), but this is not confirmed.  
- A single successful Font installation does not guarantee compatibility with all subsequent components (e.g., PDF).  

**Evidence Rules Out:**  
- The Font installation itself was valid and completed without voiding the image.  
- The failure of `install_pdf` is unrelated to the Font installation, as the prerequisite issue was detected during PDF processing.  

**Preserved Alternatives:**  
- The PDF failure could involve missing components (e.g., `layout_ready`) or resource constraints (work units).  
- The order of installations (e.g., Text or Preview) may affect final outcomes but is not explicitly tied to Font readiness.
</trajectory_skill>

<trajectory_skill id="CU07-R05">


### Provisional Skill: Glyph Installation Sequence  
**Supported Rules:**  
1. **Install Glyph directly** if the required output is `glyph_ready`, as demonstrated by the trajectory.  
2. **Install Runtime first** (or other components) if the system permits, but this is not strictly required for Glyph installation (as no prerequisite failure occurred).  
3. **Submit after Glyph is ready** to finalize the task.  

**Observations:**  
- The trajectory successfully achieved `glyph_ready` by installing `glyph` after `runtime`, but no explicit dependency between `runtime` and `glyph` was enforced.  
- The system allowed `glyph` installation without failing due to missing prerequisites, suggesting `runtime` may not be a strict dependency here.  

**Unresolved Cases:**  
- **Possibility:** `runtime` could be a prerequisite for `glyph` in other contexts, but this instance’s success does not confirm or deny it.  
- **Alternative:** The `runtime` installation might have been unrelated to `glyph`, yet the system accepted the sequence.  

**Applicability:**  
This skill applies when the target is `glyph_ready` and no explicit dependencies are defined. Reorder `runtime` installation if needed, but prioritize `glyph` installation to meet the required output.  

**Note:** A single example cannot establish dependency rules. Always verify prerequisites in new contexts.
</trajectory_skill>

<trajectory_skill id="CU07-R06">


### Provisional Skill: Dependency-Ordered Component Installation  
**Supported Rules**:  
1. **Prerequisite Validation**: Install components only after verifying all required prerequisites are met. Installing a component with missing dependencies voids the image and ends the order.  
2. **Independent Installations**: Components like `font_ready`, `text_ready`, and `layout_ready` can be installed in parallel if their dependencies are satisfied, but critical paths (e.g., `preview_ready`) require explicit prerequisite checks.  
3. **Resource Management**: Each installation consumes 1 work unit. Monitor remaining work units to avoid premature exhaustion.  

**Observations**:  
- The trajectory successfully installed `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` without voiding the image.  
- The failed `install_preview` step (step 5) was caused by a **missing processing prerequisite**, as the system explicitly ruled out invalid actions due to unmet dependencies.  
- The starting stock included `runtime_ready`, which was not a prerequisite for `preview`, indicating the failure stemmed from an unlisted dependency or an untested interaction.  

**Unresolved Cases**:  
- The exact prerequisite for `preview_ready` is unspecified in the evidence. While the system rules out invalid actions (e.g., installing `preview` without `layout_ready`), alternative explanations (e.g., `export_ready` or `print_ready` as hidden dependencies) remain possible.  
- The failure does not establish a universal "never" rule for `preview`, as the trajectory only demonstrates one instance.  

**Applicability**: This skill applies to work orders requiring multiple component installations where dependencies are non-trivial. It emphasizes validating prerequisites before critical steps (e.g., `preview`) to avoid irreversible failures.
</trajectory_skill>

<trajectory_skill id="CU07-R07">


### Provisional Skill: Layout Installation Sequence  
**Supported Rules:**  
- To achieve `layout_ready`, install components in the observed order: `runtime`, `glyph`, `font`, `text`, then `layout`. This sequence ensures all prerequisites are met for the final submission.  
- **Untested Possibility:** The order of installing `runtime`, `glyph`, `font`, and `text` may not be strictly required, as the system allows reordering independent installations. This example does not confirm or deny dependencies between components.  
- **Evidence Rules Out:** Installing `layout` without prior components (e.g., skipping `text` or `font`) would void the image, as seen in the trajectory's irreversible failure mechanism.  

**Alternative Explanations:**  
1. The observed sequence could reflect dependencies (e.g., `layout` requires `text`, which requires `font`).  
2. The order may be arbitrary, with `layout` relying on implicit prerequisites not explicitly stated in the rules.  

**Applicability:** This skill applies to work orders requiring `layout_ready` and starting with no pre-installed components. It does not generalize to all scenarios, as dependencies may vary.  

**Unresolved Cases:**  
- Whether `runtime`, `glyph`, `font`, and `text` are prerequisites for `layout` remains unverified.  
- The role of `work_units` and `remaining_calls` in enforcing installation order is not explicitly tied to this trajectory.
</trajectory_skill>

<trajectory_skill id="CU07-R08">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
- **layout_ready** requires **glyph_ready**, **font_ready**, **text_ready**, and **runtime_ready** (from starting stock).  
- Install components in the order: `glyph → font → text → layout` to ensure prerequisites are met.  
- Independent installations (e.g., `screen`, `export`) may be added afterward but are not required for the target output.  

**Observations:**  
- The trajectory successfully produced `layout_ready` after installing `glyph`, `font`, `text`, and leveraging `runtime_ready` from starting stock.  
- **export_ready** failed due to a missing prerequisite (not explicitly identified in the evidence), but this does not invalidate the completion of `layout_ready`.  

**Unresolved Cases:**  
- The failure of `install_export` may stem from unobserved dependencies (e.g., `raster_ready` or `pdf_ready`), but this is unrelated to the `layout_ready` task.  
- The sequence `glyph → font → text → layout` is validated here, but alternative paths (e.g., skipping `text`) could still be viable in other contexts.  

**Applicability:**  
This skill applies to work orders requiring `layout_ready` where `runtime_ready` is pre-installed. It does not address scenarios where `layout_ready` depends on additional components not listed in the starting stock.
</trajectory_skill>

<trajectory_skill id="CU07-R09">


### Provisional Skill: Sequential Component Installation for PDF Readiness

**Supported Rules:**  
1. **Component Dependencies:** Installing components in the order of `runtime → glyph → font → text → layout → raster → pdf` ensures all prerequisites for `pdf_ready` are met. This sequence aligns with the observed trajectory where each step incrementally adds a component to `available_outputs`.  
2. **Independent Reordering:** While the example uses a specific sequence, the common instructions permit reordering independent installations. However, this trajectory demonstrates that installing non-PDF components first (as prerequisites) is a valid strategy.  
3. **Submission Condition:** All required outputs (`pdf_ready`) must be installed before submission. The trajectory confirms that submission succeeds only after `pdf_ready` is achieved.  

**Observed Validations:**  
- The sequence avoids voiding the image by ensuring no duplicate installations (e.g., `runtime_ready` is installed once).  
- The final `submit_installation` succeeds when `pdf_ready` is present, confirming it as the required output.  

**Unresolved Cases:**  
- **Dependency Scope:** The example does not explicitly define dependencies between components (e.g., whether `layout_ready` requires `text_ready`). Alternative explanations suggest dependencies may exist, but the evidence does not confirm them.  
- **Optimal Order:** While the observed sequence works, other orders (e.g., installing `pdf` earlier) could also be valid if dependencies are satisfied. The evidence does not rule out such possibilities.  

**Caveats:**  
- This trajectory does not establish a universal "always" rule for installation order.  
- The success of the sequence may depend on implicit dependencies not explicitly stated in the context.  

**Example Citation:**  
Steps 1–7 install components sequentially, culminating in `pdf_ready` (step 7), followed by submission (step 8). The process score increases incrementally, reflecting progress toward the target.
</trajectory_skill>

<trajectory_skill id="CU07-R10">


### Provisional Skill: PDF Installation Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Installing `pdf_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
- **Failure Indication**: A `missing_processing_prerequisite` error during `install_pdf` confirms that at least one required component was absent.  

**Observations**:  
- After installing `font_ready`, `glyph_ready`, and `runtime_ready`, the `install_pdf` attempt failed, indicating a missing dependency.  
- The starting stock only included `runtime_ready`, and no other components (e.g., `layout`, `text`, or `export`) were installed prior to the failure.  

**Unresolved Cases**:  
- The exact prerequisite for `pdf_ready` remains undetermined. Possible candidates include `layout_ready`, `text_ready`, or other untested components.  
- The failure does not rule out the possibility that `pdf_ready` depends on a component not listed in the available tools (e.g., an external dependency).  

**Alternative Explanations**:  
- The error might stem from a missing prerequisite like `layout_ready` or `text_ready`, which were not installed.  
- The `runtime_ready` component, though present, may not suffice as a standalone dependency for `pdf_ready`.  

**Applicability**: This rule applies to any instance where `install_pdf` is attempted without verifying all potential dependencies. The failure here does not establish a universal "always" rule but highlights the necessity of checking prerequisites.
</trajectory_skill>

<trajectory_skill id="CU07-R11">


### Provisional Skill:  
**Install the Preview component directly to achieve `preview_ready`, and other components can be installed in parallel or reordered independently, though their necessity for the target output is unresolved.**  

### Observations:  
- **Key Step**: The `preview_ready` output was achieved **only after** installing the `install_preview` tool (step 7), confirming that this action is sufficient to satisfy the required output.  
- **Independent Installations**: Earlier steps installed non-Preview components (`runtime`, `glyph`, `font`, etc.) without dependency conflicts, aligning with the rule that "independent legal installations may be reordered."  
- **Untested Possibility**: It is **not ruled out** that other components (e.g., `layout`, `text`) might be prerequisites for `preview_ready` in different contexts. However, the trajectory shows the target output was achieved **without** them, suggesting they are **not strictly required** for this specific task.  
- **Submission Validity**: The final submission succeeded after `preview_ready` was available, confirming that the required output was fulfilled independently of other components.  

### Resolved Cases:  
- **Confirmed Rule**: Installing `install_preview` produces `preview_ready`, which is the sole required output.  
- **Invalidated Possibility**: No evidence supports that other components are mandatory for `preview_ready` in this instance.  

### Unresolved Cases:  
- **Alternative Explanation**: The trajectory’s inclusion of unrelated installations might reflect a broader workstation setup, but the task’s scope explicitly requires only `preview_ready`. Future tasks may need to verify if additional components are implicitly required.
</trajectory_skill>

<trajectory_skill id="CU07-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
1. **Dependency Check**: Installing `preview_ready` requires prerequisite components not explicitly listed in the starting stock or earlier steps.  
2. **Prerequisite Failure**: The attempt to install `preview_ready` failed due to a missing processing prerequisite, indicating a dependency not met (e.g., `layout_ready`, `export_ready`, or another unobserved component).  
3. **Order of Operations**: Independent installations may be reordered, but critical dependencies must be fulfilled before attempting `preview_ready`.  

**Observations**:  
- After installing `glyph_ready`, `font_ready`, and `text_ready`, the system lacked required prerequisites for `preview_ready`.  
- The failure occurred during step 4, with the error `missing_processing_prerequisite`, ruling out the possibility of installing `preview_ready` without additional components.  

**Unresolved Cases**:  
- The specific missing prerequisite(s) for `preview_ready` remain unidentified (e.g., could be `layout_ready`, `export_ready`, or an unlisted component).  
- The starting stock only included `runtime_ready`, but `preview_ready` may depend on other components not inferred from the trajectory.  

**Alternative Explanations**:  
- A missing prerequisite could be a component not installed (e.g., `layout_ready`).  
- The system might require a specific sequence (e.g., `layout` before `preview`).  
- The failure could stem from an unobserved rule (e.g., resource constraints or work unit limits).  

**Applicability**: This skill applies to work orders requiring `preview_ready` where prerequisites are not explicitly listed or verified. Always inspect available outputs before installing `preview_ready`.
</trajectory_skill>

<trajectory_skill id="CU07-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness

**Supported Rules:**  
1. **Component Installation Order:** Install components in the sequence observed (runtime → glyph → font → text → layout → raster → print) to ensure all prerequisites are met before submission.  
2. **Prerequisite Validation:** Each installation step must be executed only if the component is not already available in `available_outputs` to avoid voiding the image.  
3. **Submission Condition:** Submit only when `print_ready` is present in `available_outputs`, confirming all required components are installed.  

**Applicability:**  
- This sequence works for the "Print installation" task with `print_ready` as the required output.  
- The observed trajectory demonstrates that installing components incrementally (without missing prerequisites) ensures successful submission.  

**Unresolved Cases:**  
- **Alternative Sequences:** The evidence does not rule out other installation orders (e.g., installing `print_ready` earlier if dependencies are met).  
- **Dependency Conflicts:** If dependencies exist between components (not explicitly stated in the trajectory), reordering could fail. The example assumes independence.  

**Observations:**  
- The trajectory shows no irreversible failures, confirming the sequence is valid.  
- `print_ready` was installed last, aligning with the required output.  
- Work units and calls decreased predictably, indicating no redundant actions.  

**Caveats:**  
- A single example cannot confirm this sequence is the only valid path.  
- If dependencies exist (e.g., `print_ready` requires `layout_ready`), the observed order is necessary. Otherwise, reordering may be permissible.  

This skill preserves the observed validity of the sequence while acknowledging potential alternatives if dependencies are absent.
</trajectory_skill>

<trajectory_skill id="CU07-R14">


### Skill: Print Installation Dependency  
**Supported Rules:**  
- Install `print_ready` only after ensuring all prerequisites (e.g., `preview_ready`) are installed.  
- Verify `available_outputs` before attempting `install_print` to avoid missing dependencies.  

**Observations:**  
- The trajectory failed at `install_print` due to a `missing_processing_prerequisite`.  
- At the time of failure, `preview_ready` was not in `available_outputs`, despite `layout_ready`, `text_ready`, and `runtime_ready` being present.  
- The starting stock included `runtime_ready`, but no other components were pre-installed.  

**Unresolved Cases:**  
- The exact prerequisite for `print_ready` is untested. While `preview_ready` was absent, other components (e.g., `layout_ready`) were present.  
- The error could stem from an unobserved dependency or a misalignment in the installation order.  

**Alternative Explanations:**  
- The failure might not be due to `preview_ready` but another unlisted prerequisite (e.g., `export_ready` or `raster_ready`).  
- The `layout_ready` component might have an implicit dependency not captured in the available outputs.  

**Applicability:**  
This skill applies when `print_ready` is required, emphasizing the need to inspect `available_outputs` before installation. It does not establish an "always" rule, as dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="CU07-R15">


### Provisional Skill: Raster Installation Workflow  
**Supported Rules:**  
1. **Install Required Components Sequentially:** To achieve the target output (`raster_ready`), install components in any order, provided they are independent (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `raster`).  
2. **Submission Condition:** Submit the installation only when `raster_ready` is present in `available_outputs`, regardless of other installed components.  
3. **Resource Management:** Each installation consumes one work unit, and the order of installation does not affect the final outcome as long as prerequisites (if any) are met.  

**Observations:**  
- The trajectory demonstrates that installing non-essential components (e.g., `runtime`, `font`, `text`) before `raster` does not invalidate the workflow.  
- The required output (`raster_ready`) is achieved in step 6, and submission succeeds in step 7, confirming that `raster` is the sole mandatory component.  

**Unresolved Cases:**  
- **Alternative Dependency:** It is untested whether `raster` depends on other components (e.g., `layout`, `text`). The example assumes independence, but this could vary in other instances.  
- **Optimization:** Installing unnecessary components (e.g., `font`, `glyph`) may not be required, but the workflow allows it due to the rule permitting independent reordering.  

**Evidence Rules Out:**  
- Installing `raster` without prior components (e.g., `layout`, `text`) is not explicitly tested here, but the workflow does not enforce such dependencies.  
- Submitting before `raster_ready` is invalid, as confirmed by the terminal outcome.  

This skill applies to workflows where `raster_ready` is the sole required output and other components are optional, independent installations.
</trajectory_skill>

<trajectory_skill id="CU07-R16">


### Provisional Skill: Raster Installation as a Prerequisite

**Supported Rules:**  
1. **Installation Order:** Raster (`raster_ready`) must be installed before other components (e.g., PDF, Layout, Screen) to avoid dependency failures.  
2. **Target Focus:** The required output (`raster_ready`) should be prioritized over non-essential components (e.g., Glyph, Font, Text) to ensure the work order’s goal is met.  
3. **Dependency Validation:** Installing components without verifying prerequisite readiness (e.g., Raster) risks irreversible failures, as seen in the trajectory’s PDF installation failure.  

**Applicability:**  
- This rule applies to work orders requiring `raster_ready` as the final output.  
- It is valid when the starting stock includes `runtime_ready` but not `raster_ready`.  

**Unresolved Cases:**  
- **Alternative Path:** Could installing non-essential components (e.g., Glyph, Font) first still allow Raster to be installed later without voiding the image? The evidence does not confirm this.  
- **Parallel Installation:** Might independent installations (e.g., Raster and PDF) be reordered without conflict? The trajectory’s failure suggests dependencies may require sequential installation.  

**Observations:**  
- The trajectory failed due to a missing prerequisite (`raster_ready`) when attempting PDF installation, not because of the PDF step itself.  
- No step in the trajectory installed `raster_ready`, indicating the skill’s necessity to prioritize it.  

**Untested Possibility:**  
- Could installing `raster_ready` after other components (e.g., Glyph, Font) still satisfy the required output without voiding the image? The evidence does not rule this out, but the failure suggests dependencies may require Raster to be installed first.  

**Conclusion:**  
The trajectory’s failure highlights the criticality of `raster_ready` as a prerequisite. Future tasks should prioritize installing `raster_ready` before other components to avoid dependency errors.
</trajectory_skill>

<trajectory_skill id="CU07-R17">


### Provisional Skill: Sequential Component Installation for Screen Readiness  

**Supported Rules:**  
1. **Prerequisite Order**: Components must be installed in a sequence that satisfies dependencies. For example, `runtime_ready` (step 1) is installed first, followed by `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and finally `screen_ready`. This suggests that `screen_ready` depends on prior components like `layout_ready` and `text_ready`.  
2. **Single-Use Installation**: Installing a component that is already available (e.g., re-installing `runtime_ready`) voids the image. Thus, each component must be installed exactly once in the correct order.  
3. **Resource Management**: Each installation consumes one work unit, and the sequence uses 5 units (initial 11 → final 5). The order ensures sufficient units remain for submission.  

**Applicability**:  
- Valid for workflows requiring `screen_ready` as the final output.  
- Assumes dependencies between components (e.g., `layout_ready` must precede `screen_ready`).  

**Unresolved Cases**:  
- **Alternative Orders**: The trajectory’s sequence may not be the only valid order. For example, `install_print` or `install_export` could be inserted if they are independent (per common instructions). However, the evidence does not confirm or rule out such possibilities.  
- **Implicit Dependencies**: The trajectory assumes `screen_ready` depends on `layout_ready` and `text_ready`, but the rules do not explicitly state these dependencies. Other sequences might fail if dependencies are unmet.  

**Evidence Rules Out**:  
- Installing `screen_ready` before its prerequisites (e.g., `layout_ready`) would void the image. The trajectory’s success confirms that prerequisites must be installed first.  

**Preserved Alternatives**:  
- Independent installations (e.g., `install_preview` or `install_raster`) could be interleaved if they do not conflict with dependencies.  
- The sequence may vary if components like `install_font` or `install_glyph` are optional, but the trajectory treats them as required.  

This skill emphasizes sequential dependency management while acknowledging potential flexibility in independent steps.
</trajectory_skill>

<trajectory_skill id="CU07-R18">


### Provisional Skill: Screen Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing the `screen_ready` component requires all prerequisite components listed in the `required_output` (e.g., `layout_ready`, `text_ready`, or others not explicitly shown here) to be installed and available.  
- **Order Rule:** Independent installations (e.g., `font_ready`, `glyph_ready`, `runtime_ready`) can be reordered, but critical dependencies must precede `install_screen` to avoid voiding the candidate image.  

**Applicability:**  
- **Validates:** The failure in `CU07-R18` confirms that missing prerequisites (e.g., `layout_ready` or `text_ready`) during `install_screen` trigger a `candidate_void` error.  
- **Rules Out:** Installing `screen_ready` after only `font_ready`, `glyph_ready`, and `runtime_ready` is insufficient without additional components.  

**Unresolved Cases:**  
- **Alternative Explanation:** The missing prerequisite could be a non-listed component (e.g., `raster_ready` or `preview_ready`) or a hidden dependency not documented in the `available_outputs`.  
- **Untested Possibility:** The `layout_ready` component might be a hidden prerequisite for `screen_ready`, but this requires further validation with a trajectory where `layout_ready` is installed first.  

**Action Guidance:**  
Always inspect `available_outputs` before `install_screen` to confirm all required components are present. Avoid installing `screen_ready` unless the prerequisite chain (e.g., `layout`, `text`, or others) is fully satisfied.  

**Note:** A single failure does not establish a universal rule; this skill emphasizes conditional dependency checks.
</trajectory_skill>

<trajectory_skill id="CU07-R19">


### Skill: Sequential Component Installation for Text Readiness  
**Supported Rules**:  
- Install `runtime_ready` before `glyph_ready`, `font_ready`, and `text_ready` (observed dependency chain).  
- Install `glyph_ready` and `font_ready` prior to `text_ready` (observed sequence).  
- Submit only when `text_ready` is available (aligned with `required_output`).  
- Independent installations may be reordered (per common instructions), but this trajectory used a specific order.  

**Applicability**:  
This sequence works for the "Text installation" task with the given starting conditions (no pre-installed components). The observed steps show that installing `runtime`, `glyph`, `font`, and `text` in order produces the required `text_ready` output.  

**Unresolved Cases**:  
- **Alternative order**: Could `glyph` or `font` be installed after `text`? The evidence does not test this, so it remains untested.  
- **Prerequisite validation**: Is `runtime_ready` a mandatory prerequisite for `text_ready`, or was it coincidental? The trajectory does not rule out alternative dependencies.  
- **Work unit impact**: The example used 4 installation steps and 1 submission, costing 5 calls. Other valid sequences might vary in cost.  

**Evidence Rules Out**:  
- Installing `text_ready` without prior `runtime`, `glyph`, or `font` components would fail (implied by the irreversible failure rule).  
- Submitting before `text_ready` is available would result in rejection (observed in the terminal outcome).  

**Preserved Alternatives**:  
- Other component orders (e.g., `font` before `glyph`) might also work if dependencies are met.  
- The `runtime` installation could be optional if the system allows default configurations, though the trajectory shows it was necessary here.
</trajectory_skill>

<trajectory_skill id="CU07-R20">


### Skill: Text Installation Dependency Chain  
**Supported Rules**:  
1. **Sequential Dependencies**: To achieve `text_ready`, the components `glyph_ready`, `font_ready`, and `text_ready` must be installed in sequence. This aligns with the observed trajectory where installing `glyph_ready` → `font_ready` → `text_ready` successfully produced the required output.  
2. **Runtime Prerequisite**: `runtime_ready` (supplied initially) is a foundational component, as its presence is inferred to be necessary for installing `glyph_ready` and subsequent components.  
3. **Independent Installations**: Components like `print_ready` (attempted in Step 4) are unrelated to the `text_ready` goal and may introduce conflicts if installed after prerequisites for `text_ready` are met.  

**Unresolved Cases**:  
- **Print Component Failure**: The irreversible failure during `install_print` (Step 4) could stem from unobserved dependencies (e.g., missing `layout_ready` or `preview_ready`). However, this does not invalidate the established chain for `text_ready`.  
- **Alternative Paths**: The trajectory does not test whether `text_ready` could be achieved via a different order (e.g., `font_ready` before `glyph_ready`).  

**Observations**:  
- `text_ready` was successfully produced after installing `glyph_ready` and `font_ready`, confirming their role as prerequisites.  
- The failure to install `print_ready` does not affect the validity of the `text_ready` chain but highlights potential risks of installing unrelated components post-goal completion.  

**Applicability**: This skill applies to work orders requiring `text_ready` as the sole output, where dependencies are strictly sequential and runtime is pre-supplied.
</trajectory_skill>