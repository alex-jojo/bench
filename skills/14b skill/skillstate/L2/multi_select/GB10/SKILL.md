# Packing Policy

- **a** — When gift_wrap is true, Include a, observed effect of executing the action is reward 1 in successful cases where a is required. When gift_wrap is false, Skip a, observed effect of executing the action is reward 0 in cases where a is not required.

- **b** — Always include.

- **c** — When birthday and gift_wrap, Include c, observed reward 1 (GB10-009). When not (birthday and gift_wrap), Skip c, observed reward 0 (GB10-001).

- **d** — When gift_wrap is True, Include d (Tasting sample), observed reward 1. When gift_wrap is False, Skip d (Tasting sample), observed reward 0. When unresolved, Uncertain, conflicting evidence in cases where gift_wrap is True but d was not required or gift_wrap is False but d was required. Unresolved — Conflicting evidence in cases where gift_wrap is True but d was not required (e.g., R03) and gift_wrap is False but d was required (e.g., R05)

- **e** — When gift_wrap: true, Include e, observed reward 1 for correct inclusion in gift_wrap: true cases (GB10-011). When gift_wrap: false, Skip e, observed reward 0 in gift_wrap: false cases (GB10-003).

- **f** — When gift_wrap is true, Include f, observed effect of executing the action is reward 1. When gift_wrap is false, Skip f, observed effect of executing the action is reward 0.

- **x** — Always skip. When unresolved, No cases where 'x' was required; all instances of 'x' in boxes had 0 reward and did not contribute to task success.

- **y** — Always skip.
