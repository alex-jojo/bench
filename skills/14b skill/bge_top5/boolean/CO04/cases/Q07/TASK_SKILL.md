<trajectory_skill id="H02">


**Skill:**  
When a file path does not meet any of the specific conditions (a-f), the default team is `@example/core`.  

**Observations from H02:**  
- Path: `sdk/src/orders/v1/custom/codecs/dispatch_codec.ts`  
- Conditions a (payments directory), b (tests prefix), c (generated), d (v2), e (models), f (.py) all fail.  
- The incorrect submission `@example/quality` was ruled out by feedback.  

**Unresolved Alternatives:**  
- The default team could be `@example/core` or another label not explicitly tested.  
- No evidence yet links `orders` directories to specific teams beyond the default.  

**Future Guidance:**  
If a path fails all conditions (a-f), assign `@example/core` unless evidence suggests otherwise.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill Induction:**

- **Observation:** The path `sdk/tests/orders/v1/generated/models/dispatch.test.ts` triggered `@example/sdk-tooling` as the correct label.
- **Key Facts Identified:**
  - `b` (starts with `sdk/tests/`) is **true**.
  - `c` (`generated` in path) and `e` (`models` in path) are **true**.
  - `f` (ends with `.py`) is **false**.
- **Condition Mapping:**
  - **Condition 1:** If `a` (path immediately after `sdk/src/` or `sdk/tests/` is `payments`) → `@example/payments`.
  - **Condition 2:** If `b` **and** (`c` OR `d` OR `e`) → `@example/sdk-tooling`.
  - **Condition 3:** If `f` (ends with `.py`) → `@example/core`.
  - **Default:** `@example/quality`.
- **Evidence:** The example satisfies **Condition 2** (`b` and `c`/`e`), leading to `@example/sdk-tooling`. This rules out other labels (e.g., `@example/payments` for `a`, `@example/core` for `f`).
- **Unresolved Alternatives:** No other observations are provided to confirm or refute the exact ordering of conditions or the role of `d` (`v2`). However, the example supports the hypothesis that `b` combined with `c`/`e` triggers `sdk-tooling`.

**Instance-Specific Guidance:**  
For files in `sdk/tests/` with `generated`, `v2`, or `models` in their path (at any depth), assign to `@example/sdk-tooling`. If none of these conditions apply, fall back to `@example/quality`.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**  
If a file path includes the `generated` directory **and** ends with `.py`, assign to `@example/sdk-tooling`.  

**Observations from H12:**  
- Path: `sdk/src/orders/v1/generated/codecs/dispatch_codec.py`  
  - Contains `generated` (fact **c**)  
  - Ends with `.py` (fact **f**)  
  - Neither `payments` (fact **a**) nor `sdk/tests/` (fact **b**) apply  
- **Condition 3** (c OR d OR e) AND f is satisfied, mapping to `@example/sdk-tooling`  
- Submission of `@example/quality` was incorrect, confirming `@example/sdk-tooling` is correct here  

**Unresolved Alternatives:**  
- No evidence yet links `generated` + `.py` to `@example/core` or `@example/quality`  
- Further examples may refine whether `v2` (d) or `models` (e) influence team assignments differently.  

**Instance-Specific Guidance:**  
Prioritize `generated` + `.py` for `@example/sdk-tooling`. Avoid assuming `@example/quality` for files in `sdk/src/` unless `sdk/tests/` is explicitly present.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Path-to-Team Assignment

**Observation from H17**:  
- The path `sdk/src/orders/v2/generated/codecs/dispatch_codec.py` includes `generated` and `v2` (conditions c and d) and ends with `.py` (condition f).  
- The submitted label `@example/sdk-tooling` was confirmed correct.  

**Rule Established**:  
If the path does **not** satisfy **a** (directory after `sdk/src/` or `sdk/tests/` is `payments`) or **b** (starts with `sdk/tests/`), and **contains** any of:  
- `generated` (c),  
- `v2` (d),  
- `models` (e),  
- or ends with `.py` (f),  
then assign **`@example/sdk-tooling`**.  

**Unresolved Alternatives**:  
- The exact order of evaluation for c, d, e, f (e.g., whether `v2` overrides `generated`) is not tested.  
- No evidence yet links `models` (e) or `.py` (f) alone to `@example/sdk-tooling` without other conditions.  

**Instance-Specific Guidance**:  
- Prioritize checking `a` and `b` first.  
- If false, check for **any** of c, d, e, or f (in any order) to assign `@example/sdk-tooling`.  
- Default to `@example/core` if none apply.  

**Cited Trajectory**: H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for This Instance

**Observation:**  
If a file path includes `v2` and `models` components (facts **d** and **e**), it is **not** owned by `@example/quality`. The incorrect submission for trajectory **H18** (path: `sdk/src/orders/v2/custom/models/dispatch.ts`) confirms this, as the label `@example/quality` was ruled out.

**Supported by:**  
- Trajectory **H18** (input path: `sdk/src/orders/v2/custom/models/dispatch.ts`, submitted `@example/quality`, feedback: `correct: false`).

**Unresolved Alternatives:**  
- The correct label for paths with `v2` and `models` could be `@example/sdk-tooling` or `@example/core`, but this instance does not provide enough data to distinguish between them definitively.  
- Paths in `sdk/src/` that do **not** include `payments`, `generated`, `v2`, or `models` may default to `@example/core` unless other conditions apply.  

**Instance-Specific Guidance:**  
Avoid labeling files with `v2` and `models` in their path as `@example/quality`. Further data is needed to determine whether such paths map to `@example/sdk-tooling` or `@example/core`.
</trajectory_skill>