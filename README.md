# Final Assessment Part 1 - README

## Student
Ty Kobbervig

## Task A - Review Repeated Badge Scans

I implemented both duplicate badge detection approaches. The direct-comparison version checks each badge against earlier records to determine whether it has appeared before. The set-supported version uses sets to track seen and reported badge IDs.

The direct-comparison approach requires more comparisons as the number of records grows, resulting in O(n²) time complexity in the worst case. The set-supported approach uses additional memory for the sets but reduces lookup operations to approximately O(1), giving overall O(n) time complexity.

## Task B - Find a Permitted Service Route

I implemented breadth-first search (BFS) with first-parent tracking and path reconstruction. BFS finds the route with the fewest connections (hops) between the start and destination while respecting blocked locations.

This model finds the fewest connections in the graph, but it cannot determine actual travel time or physical distance because the graph only stores connectivity information. Every connection is treated as having equal cost.

## Task C - Repair a Support Shortlist

I identified and repaired two defects in the ranking algorithm:

1. Resources were being limited before scoring by iterating over `resources[:k]`, preventing some candidates from being evaluated.
2. The denominator for the score calculation used only profile tags instead of the full union of profile and resource tags.

To verify the repair, I checked the expected ranking order and independently confirmed the H04 score calculation:

- Matched weight = urgent = 3
- Union weight = account + urgent + device = 1 + 3 + 1 = 5
- Score = 3/5 = 0.600

A high match score indicates a stronger tag match according to the scoring rule, but it does not guarantee information quality, resource accuracy, or that a support issue will be resolved successfully.

## Testing and Debugging Observation

Creating independent expected results before running tests helped identify logic errors more effectively than comparing outputs from two implementations. Testing boundary cases such as empty inputs, blocked routes, duplicate tags, and limit values was useful for confirming contract compliance.

## Assistance Used

I used course materials, assignment instructions, and AI assistance to review requirements, discuss algorithm behavior, verify expected results, debug test failures, and confirm implementations. All generated suggestions were reviewed, tested, and adjusted as needed before inclusion in the final submission.
