# Notes

- **What broke & what changed:**
  1. `normalize_city` and `dedupe` in `jobfeed/feed.py` were case-sensitive. Added `.lower()` to city normalization (`city.strip().lower()`) and deduplication keys (`company`, `title`, `city`), fixing `test_city_aliases_ignore_case` and `test_dedupe_ignores_case_and_tracking_params`.
  2. `min_years` was reading `nums[-1]` (max years) instead of the minimum. Changed it to `nums[0]` (lowest/first number), fixing `test_min_years_takes_the_lowest_number`.
- **Threw away:** Nothing (kept existing structure and public function names intact).
