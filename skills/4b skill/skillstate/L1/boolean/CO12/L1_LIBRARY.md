# L1 Skill Library

## CO12-001



The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` is determined by the presence of the directory `generated` (condition c). According to the rules, if any directory component is exactly `generated`, the team is assigned to `@example/quality`. This is confirmed by the path's inclusion of `generated` in its directory structure, which satisfies condition c. The submitted label `@example/core` is incorrect, as the presence of `generated` directly maps to `@example/quality`. 

**Skill:** If the file path contains a directory component exactly named `generated`, the team is `@example/quality`.

## CO12-002



The correct team for a file is determined by evaluating the path against specific conditions in order of priority. The team is assigned as follows:

1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If any directory component is `generated`**, the team is `@example/sdk-tooling`.  
3. **If any directory component is `v2`**, the team is `@example/core`.  
4. **Otherwise**, the default team is `@example/payments`.  

This rule set ensures that test files (under `sdk/tests/`) are assigned to the quality team, while files in `v2` directories (e.g., `v2/custom/`) are assigned to the core team. Generated directories (e.g., `generated/models/`) are explicitly assigned to `sdk-tooling`. The default applies only when none of these conditions are met.  

**Testable Condition**:  
If the path starts with `sdk/tests/`, the team is `@example/quality`. Otherwise, if any directory component is `generated`, the team is `@example/sdk-tooling`. Otherwise, if any directory component is `v2`, the team is `@example/core`. Otherwise, the team is `@example/payments`.  

This logic correctly resolves the provided example, where the submitted label `@example/payments` was incorrect for paths containing `v2` or `sdk/tests/` components.

## CO12-003



The correct team for the file path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` is determined by the following rule: **if the path starts with `sdk/tests/` and contains a directory named `generated`, the team is `@example/core`**. 

This rule accounts for the contradiction in the provided example, where the submitted label `@example/quality` is marked as incorrect. The presence of `generated` in the path (condition c) overrides the initial condition (b), suggesting that the team should be determined by the `generated` directory rather than the `tests` prefix. This aligns with the idea that generated files are often part of tooling or infrastructure, which falls under `@example/core`. 

**Testable Condition**:  
If the path starts with `sdk/tests/` **and** contains a directory named `generated`, then the team is `@example/core`. Otherwise, the team is determined by the first applicable condition (e.g., `@example/quality` if the path starts with `sdk/tests/`). 

This rule resolves the discrepancy by prioritizing the `generated` directory's context over the `tests` prefix in this specific case.

## CO12-004



The correct team for the file paths is determined by the presence of the "payments" directory immediately after "sdk/src/" or "sdk/tests/". When this condition (a) is met, the team is "@example/payments". 

**Skill:**  
If the file path contains a directory component "payments" immediately following "sdk/src/" or "sdk/tests/", the team is "@example/payments". This applies regardless of deeper subdirectories or other conditions like "v2", "generated", or "models". 

**Testable Condition:**  
If condition **a** (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`) is true, then the team is `@example/payments`. Otherwise, the team is determined by other rules (e.g., "generated", "v2", or filename endings). 

This rule correctly classifies the first two paths in the example, rejecting the submitted label `@example/sdk-tooling` as incorrect.

## CO12-005



The correct team for the given paths is determined by the following rule: **If the path starts with `sdk/tests/` and contains a directory named `payments`, or if it contains a directory named `generated`, the team is `@example/core`.** 

This rule aligns with the observed correct labels for all three paths. The first path (`sdk/src/orders/...`) does not meet the conditions for `sdk/tests/` or `payments` but contains `generated`, leading to `@example/core`. The second and third paths (`sdk/tests/payments/...`) meet the `sdk/tests/` and `payments` criteria, and also contain `generated`, resulting in `@example/core`. The rule ensures that paths in `sdk/tests/payments/` or with `generated` directories are categorized under `@example/core`, while other paths fall under the default. 

**Testable Condition:**  
If the path starts with `sdk/tests/` and contains a `payments` directory, or contains a `generated` directory, then the team is `@example/core`. Otherwise, the default team is `@example/core`.

## CO12-006



The skill is: **If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), then the team is `@example/payments`**. 

This is supported by the example where the path `sdk/tests/payments/v2/...` meets condition a (the directory after `sdk/tests/` is `payments`), leading to the correct label `@example/payments`. The rule prioritizes condition a over other potential conditions (like starting with `sdk/tests/` or containing `v2`, `generated`, or `models`), ensuring consistency for files in the `payments` module. If condition a is not met, other rules (e.g., starting with `sdk/tests/` or containing `generated`) would apply, but the example confirms that condition a is the decisive factor here. 

**Testable condition**:  
If the path includes a directory component directly after `sdk/src/` or `sdk/tests/` that is exactly `payments`, then the team is `@example/payments`.

## CO12-007



The correct team for the given files is determined by the presence of the `payments` directory and the file's extension. When the directory immediately after `sdk/src/` is `payments` (condition a), and the filename ends with `.ts` (condition f), the team is `@example/quality`. This is because the `.ts` extension indicates a TypeScript file, which is typically associated with quality assurance or core functionality in the repository. The presence of `v2` and `models` in the directory further supports this, as these components often relate to quality or core modules. The conditions are evaluated in order, and since `a` is true (directory is `payments`) and `f` is true (filename ends with `.ts`), the team is determined to be `@example/quality`. 

**Skill:** If the directory after `sdk/src/` is `payments` and the filename ends with `.ts`, the team is `@example/quality`.

## CO12-008



The skill is: **If the path starts with `sdk/src` or `sdk/tests` (condition b) and the filename ends with `.py` (fact f), then the label is `@example/sdk-tooling`**. 

This rule is supported by the three observed paths, which all meet these criteria. The conditions c (generated), d (v2), and e (models) do not apply to any of the paths, so the default label (in this case, `@example/sdk-tooling`) is used. The skill ensures that files in the `sdk/src` or `sdk/tests` directories with `.py` extensions are correctly classified under `@example/sdk-tooling`, regardless of other directory structures.
