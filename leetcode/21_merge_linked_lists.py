from typing import Optional

# https://leetcode.com/problems/merge-two-sorted-lists/

# Односвязный список (для задачи):
class ListNode:
    def __init__(self, val=0, next_node=None):
        self.val = val
        self.next = next_node

    def __repr__(self):
        return f"ListNode({self.val}, {self.next})"


def build_linked_list(arr):
    dummy = ListNode()
    tail = dummy
    for val in arr:
        tail.next = ListNode(val)
        tail = tail.next
    return dummy.next


# Решение:
def merge_two_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Рекурсия
    """
    if not list1:
        return list2
    if not list2:
        return list1

    if list1.val < list2.val:
        list1.next = merge_two_lists(list1.next, list2)
        return list1
    else:
        list2.next = merge_two_lists(list2.next, list1)
        return list2


def merge_two_lists_iter(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Итеративно
    Первый вариант
    При равенстве: ноды из list1
    """
    if not list1:
        return list2
    if not list2:
        return list1

    if list2.val < list1.val:
        head = list2
        list2 = list2.next
    else:
        head = list1
        list1 = list1.next
    tail = head

    while list1 and list2:
        if list2.val < list1.val:
            tail.next = list2
            list2 = list2.next
        else:
            tail.next = list1
            list1 = list1.next
        tail = tail.next

    if not list1:
        tail.next = list2
    if not list2:
        tail.next = list1

    return head


def merge_two_lists_iter_2nd(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Итеративно
    Второй вариант, чище код
    При равенстве: ноды из list1
    """
    if not list1:
        return list2
    if not list2:
        return list1

    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list2.val < list1.val:
            tail.next = list2
            list2 = list2.next
        else:
            tail.next = list1
            list1 = list1.next
        tail = tail.next

    tail.next = list1 or list2
    return dummy.next


if __name__ == '__main__':
    lst1 = [1, 2, 3, 4, 100, 121]
    lst2 = [1, 2, 3, 4, 4, 4, 5, 6, 7, 8, 9, 10]

    linked1 = build_linked_list(lst1)
    linked2 = build_linked_list(lst2)

    print(f"list1 = {linked1}\nlist2 = {linked2}\n\nMerged:")

    print(merge_two_lists_iter_2nd(linked1, linked2))
