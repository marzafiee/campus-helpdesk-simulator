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
    def head(self):
        return self._head

    @property
    def tail(self):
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

    def remove_first(self):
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
        """converts the linked list to an array data structure - O(n) since it traverses"""
        items = []
        current = self._head  # starts at head
        while current is not None:
            items.append(current.request)
            current = current.next
        return items

    # the Processing Stack
    # class ProcessingStack:
    """"""


# the Category Tree
