---
name: dependency-r10-r19
description: |
  Provisional Skill: Account Index Handoff Workflow with Prerequisite Validation
---

### Provisional Skill: Account Index Handoff Workflow with Prerequisite Validation

**Supported Rules:**
- **Expand Account First:** To generate the `account_index`, the `expand_account` tool must be applied first to expose `source_rows` (observed in trajectory R19, step 2). This unlocks the prerequisite data for indexing.
- **Index Accounts Next:** After obtaining `source_rows`, the `index_accounts` tool must be executed to produce the required `account_index` output (missing in R19, leading to publication failure).
- **Publish Only When Ready:** Publication succeeds only when the `account_index` is present in `available_outputs` (R19 failed because this output was ungenerated).

**Applicability:**
- This sequence applies to work orders targeting `account_index` delivery. The trajectory confirms that skipping `index_accounts` (as in R19) results in incomplete output, invalidating publication.

**Unresolved Cases:**
- **Alternative Paths?** The evidence does not rule out other dependencies (e.g., `load_dictionary` or `map_lines`). However, R19’s failure occurred before these tools were invoked, so their relevance remains untested.
- **Resource Constraints?** The trajectory used 4 calls but the minimum was 3. It is unclear if skipping `inspect` (step 3) or reordering steps could reduce calls without error.

**Key Observations:**
- Trajectory R19: `expand_account` succeeded (step 2), but `account_index` was absent when `publish` was attempted (step 4). This establishes that `index_accounts` is a mandatory intermediate step.

**Workflow Adjustments:**
- [reuse skill: inspect-and-validate-prerequisites | when: before any operation | provides: prerequisite validation]
- [reuse skill: inspect-and-validate-prerequisites | when: before expand_account | provides: validate account group availability]
- [reuse skill: inspect-and-validate-prerequisites | when: before index_accounts | provides: validate source_rows existence]
- [reuse skill: inspect-and-validate-prerequisites | when: before publish | provides: validate account_index presence]

**Revised Workflow:**
1. **Validate prerequisites** for `expand_account` using [reuse skill: inspect-and-validate-prerequisites] to ensure the account group is available.
2. **Apply `expand_account`** to expose `source_rows`.
3. **Validate prerequisites** for `index_accounts` using [reuse skill: inspect-and-validate-prerequisites] to confirm `source_rows` is present.
4. **Execute `index_accounts`** to generate `account_index`.
5. **Validate prerequisites** for `publish` using [reuse skill: inspect-and-validate-prerequisites] to ensure `account_index` is available.
6. **Proceed with `publish`** only if all prerequisites are satisfied.
