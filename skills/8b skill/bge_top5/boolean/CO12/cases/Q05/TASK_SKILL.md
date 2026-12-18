<trajectory_skill id="H01">


The observation shows that the file `sdk/src/orders/v1/generated/codecs/dispatch_codec.py` is labeled `@example/core`. This path includes the directory `generated` (fact **c**) and a filename ending in `.py` (fact **f**). According to the rules, the third condition `(c OR d OR e) AND f` is satisfied, mapping to `@example/core`. This establishes that files in `generated` directories with `.py` extensions are assigned to `@example/core`. 

**Skill:**  
When a file path contains the directory `generated` (or `v2`, `models`) **and** the filename ends with `.py`, it is owned by `@example/core`. This applies even if other directories (e.g., `v2`, `models`) are present. However, the example does not confirm whether `v2` or `models` directories with `.py` files also follow this rule. Alternative explanations (e.g., `generated` being a special case) remain untested. 

**Guidance:**  
Prioritize checking for `generated`, `v2`, or `models` directories combined with `.py` filenames. If these conditions are met, assign to `@example/core`. For paths without these, evaluate `payments` (a) or `tests` (b) next, defaulting to `@example/sdk-tooling` otherwise.
</trajectory_skill>

<trajectory_skill id="H02">


The observations establish that when none of the specific conditions (a, b, c, d, e) are met, the default team "@example/sdk-tooling" is correct. This aligns with the example where the path "sdk/src/orders/v1/custom/codecs/dispatch_codec.py" did not trigger any of the conditions, leading to the default selection. However, this does not rule out the possibility that other paths might satisfy different conditions in other cases. For instance, a path containing "generated" or "models" would trigger condition c or e, respectively. The example confirms the default applies when all conditions are false, but further observations are needed to validate other scenarios. 

**Instance-specific guidance**: Prioritize checking conditions a–e in order. If none apply, default to "@example/sdk-tooling". Unresolved: Paths with "v2" or "models" in deeper directories (e.g., "sdk/src/payments/v2/models/file.py") may trigger conditions d or e, but this requires testing.
</trajectory_skill>

<trajectory_skill id="H11">


The path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` starts with `sdk/tests/`, triggering **condition b** (path starts with `sdk/tests/`), which would map to `@example/quality`. However, the feedback indicates this was incorrect. 

**Analysis**:  
The path contains the directory `generated` (condition **c**), which is a valid match. If the conditions were ordered as **a → c/d/e → b**, then **condition c** would override **b**, leading to `@example/sdk-tooling`. This aligns with the feedback, suggesting the original condition ordering may have been misinterpreted. 

**Skill**:  
Observations indicate that when a path starts with `sdk/tests/` but contains `generated`, `v2`, or `models`, the team is `@example/sdk-tooling` rather than `@example/quality`. This implies **condition c/d/e** takes precedence over **b** in such cases. The feedback rules out `@example/quality` for this path, confirming the team is `@example/sdk-tooling`. 

**Unresolved Alternative**:  
The original condition order (a → b → c/d/e) may still be correct, but the feedback suggests a priority shift, requiring further validation. 

**Label**: `@example/sdk-tooling`
</trajectory_skill>

<trajectory_skill id="H12">


The observation indicates that the path `sdk/tests/orders/v1/custom/models/test_dispatch.py` triggered the submission of `@example/payments`, which was incorrect. Evaluating the conditions:

- **Condition b** is true (path starts with `sdk/tests/`).  
- **Condition a** is false (no `payments` directory immediately after `sdk/tests/`).  
- **Conditions c/d/e** are false (no `generated`, `v2`, or `models` directory in the path).  

Since **condition b** is the first true condition, the team should be determined by its mapping. The incorrect submission of `@example/payments` rules out this label for paths matching **condition b**. The correct label for **condition b** must be `@example/quality` (as inferred from the feedback).  

**Skill**: Paths starting with `sdk/tests/` (condition b) are owned by `@example/quality`. This is supported by the feedback ruling out `@example/payments` for such paths. However, alternative mappings (e.g., condition b mapping to another team) cannot be ruled out without further observations.  

**Guidance**: For paths matching `sdk/tests/`, prioritize `@example/quality` unless additional rules override this. Unresolved: Could condition b map to a different team in other contexts.
</trajectory_skill>

<trajectory_skill id="H13">


The path `sdk/src/orders/v2/custom/codecs/dispatch_codec.ts` includes the directory component `v2`, satisfying condition **d**. This triggers the associated team label. However, the submitted label `@example/payments` was incorrect. The correct label likely maps to the team responsible for versioned SDK components, such as `@example/core`. 

**Skill Induction**:  
Observations show that directory components like `v2` (condition d) are critical for determining ownership. While `@example/payments` was incorrectly submitted, the presence of `v2` suggests a core SDK team responsibility. This rules out `@example/payments` but does not definitively confirm `@example/core` without further context. Alternative mappings (e.g., `@example/sdk-tooling`) remain plausible. Future cases with `v2` should prioritize checking condition d first, but additional rules (e.g., filename extensions or deeper directory structures) may refine the outcome.
</trajectory_skill>