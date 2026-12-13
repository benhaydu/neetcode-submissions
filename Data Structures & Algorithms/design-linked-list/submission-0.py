class ListNode:
    def __init__(self, val, nextNode=None):
        self.val = val
        self.next = nextNode
class MyLinkedList:

    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head

    def get(self, index: int) -> int:
        curr = self.head.next
        i = 0
        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.next
        return -1


    def addAtHead(self, val: int) -> None:
        newNode = ListNode(val)
        newNode.next = self.head.next
        self.head.next = newNode
        if not newNode.next:
            self.tail = newNode

    def addAtTail(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next

    def addAtIndex(self, index: int, val: int) -> None:
        prev = self.head
        for _ in range(index):
            prev = prev.next
            if not prev:          # index > length
                return
        newNode = ListNode(val, prev.next)
        prev.next = newNode
        if prev == self.tail:     # inserted at the end
            self.tail = newNode



    def deleteAtIndex(self, index: int) -> None:
        i = 0
        curr = self.head
        while i < index and curr:
            i += 1
            curr = curr.next
        
        
        if curr and curr.next:
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
            return True
        return False


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)