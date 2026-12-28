# L1 Skill Library

## CO12-001



The correct team for the file path `sdk/src/orders/v1/generated/codecs/dispatch_codec.ts` is determined by the presence of the directory `generated` (condition c). According to the rules, if any directory component is exactly `generated`, the team is assigned to `@example/quality`. This is confirmed by the path's inclusion of `generated` in its directory structure, which satisfies condition c. The submitted label `@example/core` is incorrect, as the presence of `generated` directly maps to `@example/quality`. 

**Skill:** If the file path contains a directory component exactly named `generated`, the team is `@example/quality`.

## CO12-002



The correct team for a file is determined by evaluating the path against the following conditions in this specific order:

1. **If the path starts with `sdk/tests/`**, the team is `@example/quality`.  
2. **If any directory component is `v2`**, the team is `@example/core`.  
3. **If any directory component is `generated`**, the team is `@example/sdk-tooling`.  
4. **Otherwise**, the default team is `@example/payments`.  

### Target Label  
The target label is `@example/payments` (the default), but the conditions override it based on the presence of specific components.  

### Condition on Public Facts  
- **Test Files**: Paths starting with `sdk/tests/` are assigned to `@example/quality`.  
- **v2**: Files in directories named `v2` are assigned to `@example/core`.  
- **generated**: Files in directories named `generated` are assigned to `@example/sdk-tooling`.  
- **Default**: All other files default to `@example/payments`.  

### Predicted Correctness  
The predicted correctness is **true** for paths that match the conditions (e.g., `sdk/tests/` → `quality`, `v2` → `core`, `generated` → `sdk-tooling`). The default (`payments`) is correct only when none of the above conditions apply.  

### Key Uncertainty  
The order of conditions is critical. For example, if a path contains both `v2` and `generated`, the `v2` condition takes precedence, leading to `core`. However, if a path starts with `sdk/tests/` and contains `generated`, the `sdk/tests/` condition overrides `generated`, assigning `quality`. This prioritization resolves conflicts in the cross-feedback data.  

### Final Rule  
The revised skill ensures that `sdk/tests/` is evaluated before `v2` in cases of overlap, ensuring consistency with the observed feedback. This adjustment aligns with the cross-feedback data, where paths starting with `sdk/tests/` take precedence over `v2` and `generated` in determining the team.  

**Note**: The original rule's order of conditions (test → generated → v2) was incorrect for certain cases. The revised rule prioritizes `v2` over `generated` to resolve contradictions in the cross-feedback data.

## CO12-003



The correct team for the file path `sdk/tests/orders/v1/generated/codecs/dispatch_codec.test.ts` is determined by the presence of the `generated` directory in the path. Here's the revised rule:

**Target Label**: `@example/core`  
**Condition**: If the path contains a directory named `generated` (condition c), the team is `@example/core`. Otherwise, the team is determined by the first applicable condition (e.g., `@example/quality` if the path starts with `sdk/tests/`).  

**Rationale**:  
- The original rule prioritized paths starting with `sdk/tests/` and containing `generated`, but cross-feedback examples show that `generated` alone (even in paths like `sdk/src/orders/v1/generated/...`) consistently maps to `@example/core`.  
- The presence of `generated` in the path overrides other conditions, as it is explicitly tied to infrastructure or tooling (e.g., generated code), which aligns with `@example/core`.  
- The revised rule ensures consistency with all observed examples, including the counterexample where `sdk/src/orders/v1/generated/...` is correctly assigned to `@example/core`.  

**Predicted Correctness**: The rule now correctly identifies `@example/core` for paths with `generated`, resolving contradictions in the cross-feedback data.

## CO12-004



**Target Label**: `@example/core`  
**Condition**:  
If the path contains a directory component `payments` immediately after `sdk/src/` or `sdk/tests/` **and** the filename does **not** end with `.py`, then check for the presence of any of the following in the path (in order of priority): `generated` (c), `v2` (d), or `models` (e). If any of these directories exist at any depth, the team is determined by the first matching condition. If none of these are present, the team is `@example/payments`. If the path does **not** contain `payments` immediately after `sdk/src/` or `sdk/tests/`, then check for `generated` (c), `v2` (d), or `models` (e) in order. If none of these are present, and the filename ends with `.py`, the team is `@example/core`.  

**Predicted Correctness**:  
The revised rule correctly assigns `@example/core` to paths with `generated`, `v2`, or `models` directories when `payments` is present in the hierarchy. For example, `sdk/tests/payments/v2/generated/models/refund.test.ts` is correctly mapped to `@example/core` due to the `generated` directory, resolving conflicts with earlier feedback. The rule prioritizes deeper directories (c > d > e) over the immediate `payments` directory when filename endings are not involved.  

**Key Adjustments**:  
- **Priority of deeper directories**: The rule explicitly checks `generated` (c) before `payments` in cases where both are present, ensuring paths like `sdk/tests/payments/v2/generated/models/refund.test.ts` are assigned to `@example/core`.  
- **Filename endings**: `.py` files are assigned to `@example/core` only when `payments` is not present.  
- **Order of evaluation**: Conditions are evaluated in strict order: `payments` (a), then `generated` (c), `v2` (d), `models` (e), and finally `.py` (f).  

**Uncertainty**:  
The rule remains consistent with the feedback examples, but unobserved cases (e.g., paths with `payments` and `models` but no `generated` or `v2`) are left open.  

**Final Determination**:  
For the path `sdk/tests/payments/v2/generated/models/refund.test.ts`, the team is `@example/core` due to the presence of the `generated` directory (c) in the hierarchy.

## CO12-005



The correct team for the given paths is determined by the following rule: **If the path starts with `sdk/tests/` and contains a directory named `payments`, or if it contains a directory named `generated`, the team is `@example/core`.** 

This rule aligns with the observed correct labels for all three paths. The first path (`sdk/src/orders/...`) does not meet the conditions for `sdk/tests/` or `payments` but contains `generated`, leading to `@example/core`. The second and third paths (`sdk/tests/payments/...`) meet the `sdk/tests/` and `payments` criteria, and also contain `generated`, resulting in `@example/core`. The rule ensures that paths in `sdk/tests/payments/` or with `generated` directories are categorized under `@example/core`, while other paths fall under the default. 

**Testable Condition:**  
If the path starts with `sdk/tests/` and contains a `payments` directory, or contains a `generated` directory, then the team is `@example/core`. Otherwise, the default team is `@example/core`.

## CO12-006



The target label is `@example/payments`. The revised condition prioritizes **condition a** (directory after `sdk/src/` or `sdk/tests/` is exactly `payments`) as the primary check. However, the rule must be adjusted to account for **condition f** (filename ends with `.py`), which overrides condition a in cases where the filename ends with `.py`. This is evident from counterexamples where `sdk/tests/payments/v2/generated/models/test_refund.py` and `sdk/src/payments/v2/custom/codecs/refund_codec.ts` are incorrectly labeled as `@example/core` despite meeting condition a. 

**Revised Rule**:  
If the directory immediately after `sdk/src/` or `sdk/tests/` is exactly `payments` (condition a), **and** the filename does **not** end with `.py` (condition f is false), then the team is `@example/payments`. If the filename ends with `.py` (condition f is true), the team is `@example/core`.  

**Predicted Correctness**:  
For paths meeting condition a **without** a `.py` filename, the label `@example/payments` is correct. For paths meeting condition a **with** a `.py` filename, the label `@example/core` is correct. This resolves the counterexamples by explicitly incorporating condition f as an override.  

**Uncertainty**:  
If the filename does not end with `.py` and condition a is met, the label `@example/payments` is confirmed. If the filename ends with `.py` and condition a is met, the label `@example/core` is correct. Other conditions (e.g., `generated`, `v2`, `models`) are not explicitly prioritized in this revised rule.

## CO12-007



The revised skill must reconcile the observed correctness of the first example, which does not meet the original condition (filename ends with `.ts`). The correct team for `sdk/src/payments/v1/custom/codecs/refund_codec.py` is `@example/quality`, indicating that the `.ts` condition is not a requirement. The second example (`sdk/src/payments/v2/custom/models/refund.ts`) aligns with the original logic, but the first example contradicts it. 

**Revised Skill:**  
If the directory immediately after `sdk/src/` is `payments` (condition a), the team is `@example/quality`. This is supported by the first example, where the directory is `payments` and the team is correctly labeled as `@example/quality`. The `.ts` extension is not a required condition, as the first example (with `.py`) also falls under this rule. 

**Target Label:** `@example/quality`  
**Condition:** The directory after `sdk/src/` is `payments` (condition a).  
**Predicted Correctness:** True for all cases where the directory is `payments`, regardless of file extension.  

**Uncertainty:** The original skill’s reliance on `.ts` is invalid, as the first example shows. The revised rule excludes `.ts` and focuses solely on the `payments` directory, aligning with the observed correctness of the first example.

## CO12-008



The revised skill is as follows:

**Target Label:** `@example/payments`  
**Condition:**  
If the path starts with `sdk/src/payments/` or `sdk/tests/payments/`, the label is `@example/payments`.  
Otherwise, if the path starts with `sdk/src/` or `sdk/tests/` and the filename ends with `.py`, the label is `@example/sdk-tooling`.  
Otherwise, if any of the directories `generated`, `v2`, or `models` appear in the path, the label is `@example/core`.  
Otherwise, the label is `@example/core`.

**Predicted Correctness:**  
This revised skill accounts for the cross-feedback cases where paths in `sdk/src/payments/` or `sdk/tests/payments/` are correctly labeled as `@example/payments` (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`), while other paths with `.py` files in `sdk/src/` or `sdk/tests/` are labeled `@example/sdk-tooling`. Paths containing `generated`, `v2`, or `models` are labeled `@example/core`, aligning with the observed correct labels in cross-feedback. The default `@example/core` applies when none of the conditions are met.  

**Uncertainty:**  
The revised rule leaves unobserved cases open where paths in `sdk/src/payments/` or `sdk/tests/payments/` are not labeled `@example/payments` (e.g., `sdk/src/payments/v1/custom/codecs/refund_codec.py`), but this is resolved by the explicit inclusion of `payments` in the condition. The skill now prioritizes `payments` directories first, ensuring consistency with the in-bucket and cross-feedback data.
