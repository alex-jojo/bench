<trajectory_skill id="H02">


**Skill:**  
If the path starts with `sdk/tests/` (condition **b**), assign the label `@example/sdk-tooling`. This is supported by trajectory **H02**, where the path `sdk/tests/payments/v2/custom/codecs/test_refund_codec.py` correctly triggered this rule. Other conditions (e.g., presence of `v2`, `generated`, or `models`) are not evaluated in this case due to the early match on **b**. Unresolved alternatives include whether other test paths (e.g., without `payments`) might fall under different teams, but current evidence does not rule this out.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Path-to-Team Mapping

**Observations from H09**  
If a path starts with `sdk/tests/` **and** contains any of the directory components `generated`, `v2`, or `models` **and** ends with `.py`, it maps to `@example/sdk-tooling`.  

**Evidence**  
- The path `sdk/tests/orders/v2/generated/codecs/test_dispatch_codec.py` satisfies:  
  - `b` (starts with `sdk/tests/`)  
  - `c` (contains `generated`)  
  - `d` (contains `v2`)  
  - `f` (ends with `.py`)  
- The submitted label `@example/sdk-tooling` was confirmed correct.  

**Unresolved Alternatives**  
- Other combinations of `c`, `d`, `e`, and `f` under `b` (e.g., `models` without `v2`) might also map to `@example/sdk-tooling`, but this is untested.  
- Paths under `sdk/src/` with `payments` (condition `a`) map to `@example/payments`, but this is not confirmed here.  

**Instance-Specific Guidance**  
Prioritize the rule:  
> `b AND (c OR d OR e) AND f → @example/sdk-tooling`  
If this condition is unmet, defer to other rules (e.g., `a → @example/payments`, `e AND f → @example/core`, or default to `@example/quality`).
</trajectory_skill>

<trajectory_skill id="H13">


**Provisional Skill for Path-to-Team Mapping**  
If the path starts with `sdk/tests/` **and** contains a directory named `v2` or `models` at any depth, assign to `@example/sdk-tooling`.  

**Evidence & Rationale**  
- **Trajectory H13**: Path `sdk/tests/orders/v2/custom/models/test_dispatch.py` contains `v2` and `models` directories (facts d and e). The submission `@example/quality` was incorrect, confirming that paths with `sdk/tests/` + `v2`/`models` map to `@example/sdk-tooling`.  
- **Unresolved Alternatives**: The presence of `test_` in the filename (implying tests) might suggest `@example/quality`, but the rule prioritizes `sdk/tests/` + `v2`/`models` over filename patterns.  

**Instance-Specific Guidance**  
- Prioritize conditions that match `sdk/tests/` + `v2`/`models` (fact b + d/e) before considering filename suffixes (fact f).  
- `@example/quality` is likely reserved for non-test files or other patterns not observed here.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Path-Based Team Assignment

**Observation from H17:**  
The path `sdk/src/orders/v2/custom/models/dispatch.py` contains:  
- `v2` (fact **d**),  
- `models` (fact **e**),  
- `.py` (fact **f**).  

The submitted label `@example/sdk-tooling` was **incorrect**, ruling it out for this case. The correct label must be **@example/core**, as the presence of `v2`/`models` (facts **d** and **e**) and `.py` (fact **f**) likely triggers a condition mapping to **@example/core**.  

**Key Rule Established:**  
If a path includes **`v2` or `models`** (facts **d** or **e**) **and** ends with `.py` (fact **f**), assign to **@example/core**.  

**Unresolved Alternatives:**  
- The exact condition ordering (e.g., whether `v2`/`models` alone or combined with `.py` triggers this rule) remains unclear.  
- No evidence yet links `v2`/`models` to **@example/quality** or **@example/payments**.  

**Future Guidance:**  
For paths with `v2`/`models` and `.py`, prioritize **@example/core** unless other conditions (e.g., `payments` in the correct directory) override it.
</trajectory_skill>

<trajectory_skill id="H20">


**Skill:**  
If a file path contains `generated` or `v2` directories (conditions c or d), and is not under `payments` (rule a), assign to `@example/sdk-tooling`.  

**Observations from H20:**  
- Path starts with `sdk/src/orders/` → rule a fails (not `payments`).  
- Contains `v2` and `generated` directories → conditions c/d are true.  
- Filename ends in `.ts` → condition f is false.  
- Submission of `@example/payments` was incorrect, ruling out rule a as the basis for labeling.  

**Unresolved Alternatives:**  
- No evidence yet links `orders` directory to `@example/core` or `@example/quality`.  
- Need more data to confirm if `generated`/`v2` consistently maps to `@example/sdk-tooling`.  

**Future Guidance:**  
Prioritize conditions c/d (generated/v2) over filename or deeper directory structure when rule a fails. Default to `@example/sdk-tooling` for synthetically generated code.
</trajectory_skill>