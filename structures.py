from models import Request

# this file holds Node and LinkedWaitingLine classes

"""Node class that holds 1 request and a next link, starting at None"""


class Node:
    def __init__(self, request):
        self.request = request  # the data for the node
        self.next = None  # the next link


class LinkedWaitingLine:
    """singly linked list implementation"""

    def __init__(self) -> None:
        self._head = None  # _ means internal use only
        self._tail = None  # to make adding at the end O(1)
        self._size = 0

    @property
    def head(self) -> "Node | None":
        return self._head

    @property
    def tail(self) -> "Node | None":
        return self._tail

    @property
    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def add_last(self, request) -> None:
        """enqueuing at the end of the linked list"""
        new_node = Node(request)

        # checking if the list is empty and if so both pointers point to it
        if self.is_empty():
            self._head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node  # old tail now points to new node
            self._tail = new_node  # new node is now last
        self._size += 1

    def add_first(self, request: Request) -> None:
        """adding a node (request) at the front of the linked list. this is used by undo"""
        new_node = Node(request)

        # checking if the list is empty and if so, both pointers point to it
        if self.is_empty():
            self._head = new_node
            self._tail = new_node
        else:
            new_node.next = self._head  # new node points at the old head
            self._head = new_node  # thne becomes the new head
        self._size += 1

    def remove_first(self) -> "Request | None":
        """removing (dequeueing) the front request/node"""
        if self.is_empty():
            return None
        else:
            old_head = self._head
            self._head = old_head.next
        self._size -= 1

        # if there is one node in the list, both head and tail point to it so we have to set both to None in that case otherwise tail still points at the removed node
        if self._head is None:
            self._tail = None
        old_head.next = None  # detaching the removed node from the list entirely
        return old_head.request

    def convert_to_list(self) -> list:
        """converts the linked list to a plain list - O(n) since it traverses"""
        items = []
        current = self._head  # starts at head
        while current is not None:
            items.append(current.request)
            current = current.next
        return items
        # we used a linked list here and not a python list because list.pop(0) and list.insert(0, x) shoft very element so they end up costing O(n) but with head and tail pointers, all three end operations are o(1) worst case.


# the Processing Stack
class ProcessingStack:
    """a LIFO stack from a python list where the end of the list is the top of the stack"""

    def __init__(self) -> None:
        self._values = []

    def push(self, request: Request) -> None:
        """appends to the end of the list"""
        self._values.append(request)

    def is_empty(self) -> bool:
        return not self._values

    def pop(self) -> "Request | None":
        """remove and return the top value in our stack or None if empty. O(1) amortized"""
        if self.is_empty():
            return None
        top_value = self._values[-1]  # since it's a list under the hood
        del self._values[-1]
        return top_value

    def peek(self) -> "Request | None":
        """see the first item on the stack w/out removing it"""
        if self.is_empty():
            return None
        return self._values[-1]

    def __len__(self) -> int:
        return len(self._values)

    def convert_to_list(self) -> list:
        """this copies the contents of the stack  from the bottom to the top for diaplay and testing purposes"""
        return self._values[:]


# the Category Tree
class CategoryNode:
    """defining a node in the category tree with a label and a list of child nodes"""

    def __init__(self, label: str) -> None:
        self._label = label
        self._children = []  # list of child nodes

    @property
    def label(self) -> str:
        return self._label

    @property
    def children(self) -> list:
        return self._children[
            :
        ]  # returns a copy so outside code can loop over it but can't add or remove children without using add_child to add.

    def add_child(self, node: "CategoryNode") -> None:
        """appends to children"""
        self._children.append(node)

    def is_leaf(self) -> bool:
        """answers whether children is empty"""
        return len(self._children) == 0


class CategoryTree:
    """tree of category nodes."""

    def __init__(self) -> None:
        self._root = CategoryNode("Campus Helpdesk")

        academic = CategoryNode("Academic Support")
        it_support = CategoryNode("IT Support")
        self._root.add_child(academic)
        self._root.add_child(it_support)

        academic.add_child(CategoryNode("Course Registration"))
        academic.add_child(CategoryNode("Timetable Enquiry"))

        it_support.add_child(CategoryNode("Wi-Fi"))
        it_support.add_child(CategoryNode("Learning Platform"))

    @property
    def root(self) -> CategoryNode:
        return self._root

    # recursive display
    def display(self) -> list:
        """returns the hierarchy as indented lines, with the root first (pre-order)."""
        lines = []
        self._display_from(self._root, 0, lines)
        return lines

    def _display_from(self, node: CategoryNode, depth: int, lines: list) -> None:
        lines.append("    " * depth + node.label)
        for child in node.children:
            self._display_from(child, depth + 1, lines)

    # performing recursive search and validation checks
    def find(self, label: str) -> "CategoryNode | None":
        """returns the node with this given label, or None."""
        return self._find_from(self._root, label)

    def _find_from(self, node: CategoryNode, label: str) -> "CategoryNode | None":
        if node.label == label:
            return node
        for child in node.children:
            found = self._find_from(child, label)
            if found is not None:
                return found
        return None

    def is_valid_category(self, label: str) -> bool:
        """returns true(i.e valid) only if the label exists in the tree AND is a leaf."""
        node = self.find(label)
        return node is not None and node.is_leaf()

    def leaf_labels(self) -> list:
        """collect leaf labels by walking the tree (used by tests)."""
        leaves = []
        self._collect_leaves(self._root, leaves)
        return leaves

    def _collect_leaves(self, node: CategoryNode, leaves: list) -> None:
        if node.is_leaf():
            leaves.append(node.label)
        for child in node.children:
            self._collect_leaves(child, leaves)
