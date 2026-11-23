from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        """
        LeetCode 21: Merge Two Sorted Lists (Easy)

        Reuse the existing nodes while repeatedly linking the smaller head of
        the two sorted lists. Append the remaining list after one is exhausted.

        Complexity:
        - Time: O(m + n)
        - Extra space: O(1)
        """
        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        tail.next = list1 or list2
        return dummy.next


def build_linked_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode()
    tail = dummy

    for value in values:
        tail.next = ListNode(value)
        tail = tail.next

    return dummy.next


def linked_list_to_list(head: Optional[ListNode]) -> list[int]:
    values: list[int] = []
    while head:
        values.append(head.val)
        head = head.next
    return values


if __name__ == "__main__":
    solution = Solution()
    test_cases = [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([-3, -1, 2], [-2, 0, 4], [-3, -2, -1, 0, 2, 4]),
    ]

    for index, (first, second, expected) in enumerate(test_cases, start=1):
        result = solution.mergeTwoLists(
            build_linked_list(first), build_linked_list(second)
        )
        result_values = linked_list_to_list(result)
        assert result_values == expected, (
            f"Test {index} failed: expected {expected}, got {result_values}"
        )
        print(f"Test {index:02d}: PASSED")

    print("All tests passed successfully!")
