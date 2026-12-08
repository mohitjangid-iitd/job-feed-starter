# Notes

- **What broke & what changed:**
  1. `normalize_city` and `dedupe` in `jobfeed/feed.py` were case-sensitive. Added `.lower()` to city normalization (`city.strip().lower()`) and deduplication keys (`company`, `title`, `city`), fixing `test_city_aliases_ignore_case` and `test_dedupe_ignores_case_and_tracking_params`.
  2. `min_years` was reading `nums[-1]` (max years) instead of the minimum. Changed it to `nums[0]` (lowest/first number), fixing `test_min_years_takes_the_lowest_number`.
  3. `search()` ignored `fresher_only=False` (re-applied the fresher filter), filtered city before normalizing (so `Bengaluru` missed "Bangalore" posts) and deduped twice. Rewrote it as dedupe -> normalize -> fresher filter -> city -> role.
  4. Added FastAPI `GET /jobs?city=&q=&fresher_only=true` in `app.py`, sorted newest first by `posted_on` (ISO dates, so string sort is correct).
- **Threw away:** Nothing from the original code. Dropped my own drafts: multi-key date lookup and datetime parsing (unneeded for ISO dates).