# Notes
1. Broke: normalize_city looked up aliases with the original case, so "Bangalore" never matched. Fixed by lowercasing first.
2. Broke: min_years took the last number, so "0-2 yrs" gave 2. Now takes the first (all 325 posts parse, ranges are low-to-high).
3. Broke: dedupe was case-sensitive. Key is now lowercased company + title + normalized city. URL is not in the key.
4. Also found: fresher_feed deduped before filtering, which dropped fresher copies of duplicates (164 -> 176 posts). Now filters first. Judgment call, a different reading of "duplicate" would differ.
5. Added search() and GET /jobs?city=&q= (Flask). Optional fresher_only=false. Sorted newest first.
6. Threw away: a URL-based dedupe key, since the ISSUE defines duplicates as company + title + city.
7. Could not do: deploy yet. Also no tests of my own for search() or the endpoint, only manual checks.