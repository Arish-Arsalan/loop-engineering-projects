# Fix Loop — spine

Read first, written last, by every beat of the fix loop.

## Fixed so far
- average() now raises ValueError on an empty list instead of crashing with ZeroDivisionError
- is_palindrome() now ignores case and spaces before comparing
- dedupe_preserve_order() now uses a seen-set + list to preserve first-seen order instead of an unordered set

## Still failing
(none — all 4 tests pass)

## Notes for next run
Project complete. All fixes reviewed and accepted one at a time, each verified against real pytest output before moving to the next.