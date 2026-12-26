# Section Policy

- **a** — Always include.

- **b** — Include if support_requested is true. Skip if support_requested is false.

- **c** — Always include. Include if cohort_training == true. Skip if cohort_training == false.

- **d** — Include if company_equipment is true. Skip if company_equipment is false. Unresolved — Conflicting evidence exists for cases where company_equipment is false but d was added (e.g., R01, R05, R10, R14, R15, R19). These cases show d was included with task success, suggesting potential exceptions to the rule. However, the majority of training data aligns with company_equipment being the primary condition.

- **e** — When support_requested is true, Include e, which contributes to task success as confirmed by cases where support_requested is true and e was added (e.g., R01, R11, R13). When support_requested is false, Skip e, as adding it does not contribute to task success in most cases (e.g., R03, R09, R18, R20).

- **f** — Include if normally_remote is true. Skip if normally_remote is false. Unresolved — R1

- **x** — Include if support_requested is true or cohort_training is true. Skip if support_requested is false and cohort_training is false. Unresolved. Unresolved — The evidence contains conflicting cases where 'x' was rewarded when either support_requested or cohort_training was true (OL05-014), but also cases where 'x' was not rewarded despite support_requested being true (OL05-006). This inconsistency prevents a definitive rule from being derived without additional data.

- **y** — Include if support_requested is true. Skip if support_requested is false. Always skip. Unresolved — The evidence does not conclusively determine whether 'y' is required in all cases. While 'y' was rewarded in some cases where support_requested is true (OL05-015), task success varied regardless of 'y's inclusion. Cases where 'y' was added with support_requested false (e.g., R08) resulted in success, but others (R18) did not. The policy does not clearly tie 'y' to any single fact or combination of facts consistently across all training cases.
