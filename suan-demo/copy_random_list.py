from typing import Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None
        cur = head
        # 第一步： 插入拷贝节点
        while cur:
            copy = Node(cur.val)
            copy.next = cur.next
            cur.next = copy
            cur = copy.next

        # 第二步 设置拷贝节点的random
        cur = head
        while cur:
            copy = cur.next
            if cur.random:
                copy.random = cur.random.next
            cur = copy.next

        # 第三步 拆分两个链表
        cur = head
        copy_head = head.next
        while cur:
            copy = cur.next
            cur.next = copy.next
            cur = cur.next
            if cur:
                copy.next = cur.next
        return copy_head
