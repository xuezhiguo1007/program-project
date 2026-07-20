from typing import Optional


class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        """指定k个链表反转"""
        dummy = ListNode(0)
        dummy.next = head
        pre = dummy
        while True:
            # 1.找到当前组最后一个节点end
            end = pre
            for _ in range(k):
                end = end.next
                if not end:
                    return dummy.next

            # 2.记录下一组起点，断开当前组尾部
            start = pre.next
            next_group = end.next
            end.next = None

            # 3.反转当前k个节点
            def reverse(node: ListNode):
                prev = None
                cur = node
                while cur:
                    next = cur.next
                    cur.next = prev
                    prev = cur
                    cur = next
                return prev
            new_start = reverse(start)
            # 4.拼接回链表
            pre.next = new_start
            start.next = next_group
            pre = start

