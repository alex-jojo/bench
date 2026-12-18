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