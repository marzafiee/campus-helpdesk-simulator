"""these are the two sorts for the report. both sort by (estimated_minutes, request_id) and both work on a COPY
every key comparison goes through comes_before() so the COMPARISON COUNT IS FAIR between the two sorts

functions in this file:

reset_comparisons()
    docstring: sets the comparison counter back to 0
    why: starts each algorithm run with an independent count
    scenario: reset_comparisons() -> the next get_comparisons() returns 0
get_comparisons()
    docstring: returns the current comparison count
    why: reports how many key checks the last run made
    scenario: after reset_comparisons(), get_comparisons() -> 0
comes_before(a, b)
    docstring: counts ONE comparison and answers: does a's key come before b's key? with the parameters:
    why: counts each comparison in one shared place using minutes then request ID
    scenario: comes_before(request_b, request_c) -> True when Student B has 5 minutes and Student C has 10
insertion_sort(requests)
    docstring: returns a new sorted list using insertion sort - the input list is not changed
    why: provides insertion ordering in O(n^2) worst case and O(n) best case, without changing the input
    scenario: insertion_sort([request_a, request_b]) -> [request_b, request_a] for 15-minute Student A and 5-minute Student B
merge_sort(requests)
    docstring: returns a new sorted list using top-down merge sort - the input list is not changed
    why: provides O(n log n) ordering on a copy for larger reports
    scenario: merge_sort([request_a, request_b]) -> [request_b, request_a] for 15-minute Student A and 5-minute Student B
_merge(left, right)
    docstring: merges two sorted lists into one sorted list
    why: combines ordered halves while sending every key check through comes_before()
    scenario: _merge([request_b], [request_a]) -> [request_b, request_a] when their times are 5 and 15 minutes"""

_comparisons = 0  # module-level counter shared by both sorts


def reset_comparisons() -> None:
    """sets the comparison counter back to 0"""
    global _comparisons
    _comparisons = 0


def get_comparisons() -> int:
    """returns the current comparison count"""
    return _comparisons


def comes_before(a, b) -> bool:
    """counts ONE comparison and answers: does a's key come before b's key? with the parameters:
    a (Request) - the request we are placing
    b (Request) - the request we compare it against
    """
    global _comparisons
    _comparisons += 1
    return (a.estimated_minutes, a.request_id) < (b.estimated_minutes, b.request_id)


def insertion_sort(requests: list) -> list:
    """returns a new sorted list using insertion sort - the input list is not changed"""
    result = requests[:]  # work on a copy
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        # shift bigger items right while current belongs before them
        while j >= 0 and comes_before(current, result[j]):
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current  # drop current into the gap
    return result


def merge_sort(requests: list) -> list:
    """returns a new sorted list using top-down merge sort - the input list is not changed"""
    if len(requests) <= 1:  # base case: 0 or 1 items is already sorted
        return requests[:]
    mid = len(requests) // 2
    left = merge_sort(requests[:mid])
    right = merge_sort(requests[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    """merges two sorted lists into one sorted list"""
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if comes_before(right[j], left[i]):
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    # one side is finished: copy the rest of the other side, no comparisons
    while i < len(left):
        merged.append(left[i])
        i += 1
    while j < len(right):
        merged.append(right[j])
        j += 1
    return merged