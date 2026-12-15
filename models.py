## Request class
"""this is one student's ticket. it stores its own details and status. it does not hand out its own ID and does not validate anything - Helpdesk does
so the REQUEST HOLDS THE DATA and the CONTROLLER MAKES THE DECISIONS

functions in this file:

class Request
    __init__(request_id, student_alias, category, description, estimated_minutes)
        docstring: initialise a new request with the parameters:
        why: stores each detail once in protected attributes so the registry, line and stack share one record
        scenario: Request(1, "Student A", "Course Registration", "Cannot add elective", 15) -> new request with status "Pending"
    getters: request_id, student_alias, category, description, estimated_minutes, status
        docstring: none
        why: read-only access keeps outside code from reassigning a request field
        scenario: r.status -> "Pending"; assigning r.status = "Done" -> AttributeError
    mark_processed()
        docstring: sets the status to processed
        why: provides one controlled way to mark a request complete
        scenario: after Helpdesk.process_next() takes request 1, r.status -> "Processed"
    mark_pending()
        docstring: sets the status to pending
        why: restores the state when processing is undone
        scenario: after Helpdesk.undo() restores request 1, r.status -> "Pending"
    __str__()
        docstring: none
        why: gives the CLI one readable representation of all request details
        scenario: str(r) -> "#1 | Student A | Course Registration | Cannot add elective | 15 minutes | Pending"""


class Request:
    def __init__(
        self,
        request_id: int,
        student_alias: str,
        category: str,
        description: str,
        estimated_minutes: int,
    ) -> None:
        """initialise a new request with the parameters:
        request_id (int) - unique identifier for this request (assigned by Helpdesk)
        student_alias (str) - student who submitted the request
        category (str) - category of the request
        description (str) - description of the request
        estimated_minutes (int) - estimated time in minutes to resolve the request
        """
        self._request_id = request_id
        self._student_alias = student_alias
        self._category = category
        self._description = description
        self._estimated_minutes = estimated_minutes
        self._status = "Pending"  # default instance var

    # getters for each protected attribute:
    @property
    def request_id(self):
        return self._request_id

    @property
    def student_alias(self):
        return self._student_alias

    @property
    def category(self):
        return self._category

    @property
    def description(self):
        return self._description

    @property
    def estimated_minutes(self):
        return self._estimated_minutes

    @property
    def status(self):
        return self._status

    def mark_processed(self) -> None:
        """sets the status to processed"""
        self._status = "Processed"

    def mark_pending(self) -> None:
        """sets the status to pending"""
        self._status = "Pending"

    # str function to read output
    def __str__(self) -> str:
        return (f"#{self._request_id} | {self._student_alias} | {self._category} | "
                f"{self._description} | {self._estimated_minutes} minutes | {self._status}")