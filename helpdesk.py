from models import Request
from structures import LinkedWaitingLine, ProcessingStack, CategoryTree
# from sorting import insertion_sort, merge_sort


class Helpdesk:
    """coordinates registration, FIFO processing, undo, lookup and reports."""
    def __init__(self) -> None:
        self._registry = []      # every Request, in the order of registration
        self._next_id = 1
        self._waiting_line = LinkedWaitingLine()
        self._stack = ProcessingStack()
        self._tree = CategoryTree()

    @property
    def registry(self) -> list:
        return self._registry[:]   # a copy, so callers cannot edit ours

    @property
    def waiting_line(self) -> LinkedWaitingLine:
        return self._waiting_line

    @property
    def stack(self) -> ProcessingStack:
        return self._stack

    @property
    def tree(self) -> CategoryTree:
        return self._tree

    @property
    def next_id(self) -> int:
        return self._next_id

    # registration
    def register(self, alias, category, description, minutes):
        """this validates the parameters then creates them if they pass. it returns the new Request and raises an error if it's invalid."""
        if not isinstance(alias, str) or alias.strip() == "":
            raise ValueError("Student alias must be non-empty text.")
        if not isinstance(description, str) or description.strip() == "":
            raise ValueError("Description must be non-empty text.")
        if not isinstance(category, str) or not self._tree.is_valid_category(category):
            raise ValueError("Category must be one leaf of the category tree.")
        if isinstance(minutes, bool):          # True/False are ints in Python
            raise ValueError("Minutes must be a positive whole number.")
        if not isinstance(minutes, int) or minutes <= 0:
            raise ValueError("Minutes must be a positive whole number.")

        # when all checks passed, we can now change state.
        request = Request(self._next_id, alias.strip(), category,
                          description.strip(), minutes)
        self._registry.append(request)
        self._waiting_line.add_last(request)
        self._next_id += 1
        return request

    def load_samples(self, samples: list) -> int:
        """registers each (alias, category, description, minutes) tuple. it returns count added."""
        added = 0
        for alias, category, description, minutes in samples:
            try:
                self.register(alias, category, description, minutes)
                added += 1
            except ValueError:
                pass          # skips an invalid sample record
        return added

    # processing and undo stuff
    def process_next(self) -> "Request | None":
        """moves the front request to the stack as Processed. returns None if line is empty."""
        if self._waiting_line.is_empty():
            return None
        request = self._waiting_line.remove_first()
        request.mark_processed()
        self._stack.push(request)
        return request

    def undo(self) -> "Request | None":
        """moves the top of the stack back to the FRONT of the line as Pending. returns None if empty."""
        if self._stack.is_empty():
            return None
        request = self._stack.pop()
        request.mark_pending()
        self._waiting_line.add_first(request)
        return request

    # lookup
    def find_by_id(self, request_id) -> "Request | None":
        """performs a linear scan of the registry and returns the Request or None."""
        for request in self._registry:
            if request.request_id == request_id:
                return request
        return None

    # views
    def waiting_requests(self) -> list:
        return self._waiting_line.convert_to_list()

    def category_lines(self) -> list:
        return self._tree.display()

    def sorted_report(self, algorithm: str):
        """sorts a COPY of the registry. the algorithm we use here is 'insertion' or 'merge'; else None."""
        report_copy = self._registry[:]        # this is a new list with the same Request references
        if algorithm == "insertion":
            return insertion_sort(report_copy)
        if algorithm == "merge":
            return merge_sort(report_copy)
        return None
