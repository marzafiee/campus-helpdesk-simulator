"""these are the Section 9 tests. each test starts from a fresh Helpdesk and uses plain assert
sorted() is ONLY USED HERE as the reference answer. run: python tests.py"""

import random
from helpdesk import Helpdesk
from models import Request
from sorting import insertion_sort, merge_sort


# helpers
def ids(requests) -> list:
    """returns just the IDs of a list of requests"""
    return [r.request_id for r in requests]


def check_invariants(h: Helpdesk) -> None:
    """checks every request is in exactly one place with the right status"""
    waiting = h.waiting_requests()
    stacked = h.stack.convert_to_list()
    assert len(h.registry) == len(waiting) + len(stacked)
    assert len(h.waiting_line) == len(waiting)  # size matches real node count
    for r in h.registry:
        in_line = sum(1 for w in waiting if w is r)
        in_stack = sum(1 for s in stacked if s is r)
        assert in_line + in_stack == 1, f"request {r.request_id} not in exactly one place"
    assert all(r.status == "Pending" for r in waiting)
    assert all(r.status == "Processed" for r in stacked)
    assert sorted(ids(h.registry)) == list(range(1, len(h.registry) + 1))


def snapshot(h: Helpdesk):
    """records registry order, line order, stack order, statuses and next ID so we can spot any change"""
    return (ids(h.registry), ids(h.waiting_requests()), ids(h.stack.convert_to_list()),
            [r.status for r in h.registry], h.next_id)


def worked_example_helpdesk() -> Helpdesk:
    """returns a fresh helpdesk with Students A, B and C registered (worked example start)"""
    h = Helpdesk()
    h.register("Student A", "Course Registration", "Cannot add elective", 15)
    h.register("Student B", "Wi-Fi", "No connection", 5)
    h.register("Student C", "Learning Platform", "Page will not load", 10)
    return h


# tests
def test_empty_cases():
    """empty processing, undo and report change nothing; both sorts handle 0 and 1 items"""
    h = Helpdesk()
    before = snapshot(h)
    assert h.process_next() is None
    assert h.undo() is None
    assert h.sorted_report("insertion") == []
    assert h.sorted_report("merge") == []
    assert snapshot(h) == before
    assert insertion_sort([]) == [] and merge_sort([]) == []
    one = [Request(1, "S", "Wi-Fi", "d", 5)]
    assert ids(insertion_sort(one)) == [1] and ids(merge_sort(one)) == [1]


def test_one_node_trap():
    """processing the only request resets head AND tail; the line then works like new"""
    h = Helpdesk()
    h.register("Student A", "Wi-Fi", "d", 5)
    assert h.process_next().request_id == 1
    line = h.waiting_line
    assert line.head is None and line.tail is None and len(line) == 0
    h.register("Student B", "Wi-Fi", "d", 5)
    assert line.head is line.tail and len(line) == 1
    assert h.process_next().request_id == 2
    check_invariants(h)


def test_fifo_order():
    """requests are processed in the same order they were registered"""
    h = Helpdesk()
    for letter in "ABCDE":
        h.register(f"Student {letter}", "Wi-Fi", "d", 5)
    assert ids(h.registry) == [1, 2, 3, 4, 5]
    assert all(r.status == "Pending" for r in h.registry)
    processed = [h.process_next().request_id for _ in range(5)]
    assert processed == [1, 2, 3, 4, 5]
    check_invariants(h)


def test_worked_example():
    """the full Section 7 table, including repeated undo after an intervening registration"""
    h = worked_example_helpdesk()
    assert ids(h.waiting_requests()) == [1, 2, 3] and ids(h.stack.convert_to_list()) == []
    h.process_next()
    assert ids(h.waiting_requests()) == [2, 3] and ids(h.stack.convert_to_list()) == [1]
    h.register("Student D", "Timetable Enquiry", "Clash", 5)
    assert ids(h.waiting_requests()) == [2, 3, 4] and ids(h.stack.convert_to_list()) == [1]
    h.process_next()
    assert ids(h.waiting_requests()) == [3, 4] and ids(h.stack.convert_to_list()) == [1, 2]
    assert h.undo().request_id == 2
    assert ids(h.waiting_requests()) == [2, 3, 4] and ids(h.stack.convert_to_list()) == [1]
    assert h.undo().request_id == 1
    assert ids(h.waiting_requests()) == [1, 2, 3, 4] and ids(h.stack.convert_to_list()) == []
    assert all(r.status == "Pending" for r in h.registry)
    for algorithm in ("insertion", "merge"):
        assert ids(h.sorted_report(algorithm)) == [2, 4, 3, 1]
    assert ids(h.registry) == [1, 2, 3, 4]
    assert ids(h.waiting_requests()) == [1, 2, 3, 4]
    assert h.undo() is None
    check_invariants(h)


def test_invalid_input_changes_nothing():
    """every bad input raises ValueError and leaves IDs, registry, line, stack and statuses unchanged"""
    h = worked_example_helpdesk()
    h.process_next()
    before = snapshot(h)
    bad_inputs = [
        ("Student X", "Printing", "d", 5),            # not in tree
        ("Student X", "IT Support", "d", 5),          # internal node
        ("Student X", "Academic Support", "d", 5),    # internal node
        ("Student X", "Campus Helpdesk", "d", 5),     # root
        ("", "Wi-Fi", "d", 5),                        # blank alias
        ("   ", "Wi-Fi", "d", 5),                     # whitespace alias
        ("Student X", "Wi-Fi", "", 5),                # blank description
        ("Student X", "Wi-Fi", "   ", 5),             # whitespace description
        ("Student X", "Wi-Fi", "d", 0),               # zero
        ("Student X", "Wi-Fi", "d", -3),              # negative
        ("Student X", "Wi-Fi", "d", "15"),            # string
        ("Student X", "Wi-Fi", "d", 2.5),             # float
        ("Student X", "Wi-Fi", "d", True),            # bool
    ]
    for alias, category, description, minutes in bad_inputs:
        rejected = False
        try:
            h.register(alias, category, description, minutes)
        except ValueError:
            rejected = True
        assert rejected, f"accepted bad input {(alias, category, description, minutes)}"
        assert snapshot(h) == before
    request = h.register("Student E", "Wi-Fi", "d", 5)
    assert request.request_id == 4                    # no ID was used up
    check_invariants(h)


def test_lookup_and_tree():
    """existing and missing IDs; all four leaves found by walking the tree; internal labels rejected"""
    h = worked_example_helpdesk()
    found = h.find_by_id(2)
    assert found is not None and found.student_alias == "Student B"
    assert h.find_by_id(99) is None and h.find_by_id(0) is None
    tree = h.tree
    leaves = tree.leaf_labels()
    for label in ("Course Registration", "Timetable Enquiry", "Wi-Fi", "Learning Platform"):
        assert label in leaves and tree.is_valid_category(label)
    assert len(leaves) == 4
    for label in ("Campus Helpdesk", "Academic Support", "IT Support"):
        assert tree.find(label) is not None and not tree.is_valid_category(label)
    lines = h.category_lines()
    assert len(lines) == 7
    assert [line.strip() for line in lines] == [
        "Campus Helpdesk", "Academic Support", "Course Registration",
        "Timetable Enquiry", "IT Support", "Wi-Fi", "Learning Platform"]
    assert lines[2].startswith("        ")           # depth 2 indentation


def make_records(n, order):
    """builds n test requests with repeated minutes (so ties happen) in the given order"""
    records = [Request(i, f"S{i}", "Wi-Fi", "d", (i % 7) + 1) for i in range(1, n + 1)]
    if order == "descending":
        records = records[::-1]
    elif order == "shuffled":
        random.Random(7).shuffle(records)
    return records


def test_sorts_all_orders():
    """both sorts match sorted() on ascending, descending and shuffled input; ties go to the smaller ID"""
    for order in ("ascending", "descending", "shuffled"):
        data = make_records(30, order)                 # many equal minutes -> ties
        original = ids(data)
        expected = ids(sorted(data, key=lambda r: (r.estimated_minutes, r.request_id)))
        for sort in (insertion_sort, merge_sort):
            result = sort(data)
            assert ids(result) == expected, f"{sort.__name__} failed on {order}"
            assert sorted(ids(result)) == list(range(1, 31))   # no missing/duplicate
            assert ids(data) == original               # input list unchanged
    tie = [Request(3, "S", "Wi-Fi", "d", 5), Request(1, "S", "Wi-Fi", "d", 5)]
    assert ids(insertion_sort(tie)) == [1, 3] and ids(merge_sort(tie)) == [1, 3]


def test_reports_preserve_state_after_mixed_ops():
    """after mixed operations, generating either report changes nothing and the one-place rule holds"""
    h = Helpdesk()
    for i, minutes in enumerate([9, 3, 7, 3, 1, 8], start=1):
        h.register(f"Student {i}", "Learning Platform", "d", minutes)
    h.process_next(); h.process_next(); h.undo(); h.process_next(); h.process_next()
    h.register("Student 7", "Wi-Fi", "d", 2)
    check_invariants(h)
    before = snapshot(h)
    statuses = [(r.request_id, r.status) for r in h.registry]
    for algorithm in ("insertion", "merge"):
        report = h.sorted_report(algorithm)
        assert snapshot(h) == before
        assert len(report) == len(h.registry)
    assert [(r.request_id, r.status) for r in h.registry] == statuses
    check_invariants(h)


TESTS = [test_empty_cases, test_one_node_trap, test_fifo_order, test_worked_example,
         test_invalid_input_changes_nothing, test_lookup_and_tree,
         test_sorts_all_orders, test_reports_preserve_state_after_mixed_ops]


def run_all() -> None:
    """runs every test, prints PASS or FAIL with its name, then the total"""
    passed = 0
    for test in TESTS:
        try:
            test()
            print(f"PASS  {test.__name__}")
            passed += 1
        except AssertionError as error:
            print(f"FAIL  {test.__name__}: {error}")
    print(f"\n{passed} / {len(TESTS)} tests passed")


if __name__ == "__main__":
    run_all()