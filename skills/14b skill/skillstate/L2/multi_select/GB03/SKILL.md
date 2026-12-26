# Packing Policy

- **a** — Include a (Tea) as it is present in all successful sealed boxes and earns a reward of 1 for its first pack in every case where it is required.

- **b** — Always include.

- **c** — When birthday is true, Include 'c' (Birthday card) as it is required when the order's 'birthday' attribute is true, as seen in cases like R03, R05, R11 where task success was achieved with 'c' packed. However, in cases like R01 and R06, even with 'c' packed, task success was false, indicating other items might be required alongside 'c'. When birthday is false, Skip 'c' (Birthday card) as it is not required when the order's 'birthday' attribute is false, as seen in cases like R07 where packing 'c' did not earn a reward and task success was false.

- **d** — When gift_wrap is true, Include d, observed effect of executing the action is reward 1 in successful cases where gift_wrap is true (e.g., R03, R05, R10, R12, R14, R16, R18, R20). When gift_wrap is false, Skip d, observed effect of executing the action is reward 0 in cases where gift_wrap is false (e.g., R06, R15).

- **e** — When gift_wrap is true, Include e (Decorative ribbon) with reward 1 for first pack. When gift_wrap is false, Skip e (Decorative ribbon) with reward 0 for first pack.

- **f** — When gift_wrap: true, Include f, observed reward 1 in cases where gift_wrap was true (GB03-012). When gift_wrap: false, Skip f, observed reward 0 in cases where gift_wrap was false (GB03-004). Unresolved — Conflicting outcomes in cases with gift_wrap: true where f was packed (reward 1) but task_success was false (R04), and cases where f was not packed but task_success was true (R03).

- **x** — Always skip.

- **y** — Always skip.
