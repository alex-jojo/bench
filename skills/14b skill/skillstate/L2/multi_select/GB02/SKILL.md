# Packing Policy

- **a** — Include 'a' (Tea) as it is the first required item, earning 1 reward upon initial packing regardless of order attributes. Supported by buckets GB02-006 and case outcomes where 'a' was rewarded in 9/20 cases even with varying attributes.

- **b** — Always include.

- **c** — When birthday is true, Include item 'c' (Birthday card) with observed reward 1 for first pack in cases where 'birthday' is true (e.g., GB02-008, R08, R11, R14). When birthday is false, Skip item 'c' (Birthday card) with observed reward 0 for first pack in cases where 'birthday' is false (e.g., GB02-001, R13, R15).

- **d** — When first_order is true, Include d, observed reward 1 (required item). When first_order is false, Skip d, observed reward 0 (unneeded item).

- **e** — When gift_wrap is true, Include 'e' (Decorative ribbon), observed effect: reward 1 for first pack of required item. When gift_wrap is false, Skip 'e' (Decorative ribbon), observed effect: no reward for unneeded item.

- **f** — When courier is true, Include 'f' (Extra cushioning pad) when courier delivery is true. This is supported by cases where 'f' was rewarded (1) under courier: true (e.g., profiles 16, 21, 25, 27, 28, 30) and task success was achieved when 'f' was included with correct other items. However, exceptions like profile-22 (where 'f' was rewarded but task failed due to other items) suggest that 'f' is a necessary but not sufficient condition for success. Supporting buckets: GB02-003, GB02-011.

- **x** — Always skip.

- **y** — Always skip.
