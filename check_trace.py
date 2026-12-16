"""앞뒤 순회를 한 화면에서 비교하고, 힙이 넣고 꺼낼 때 배열이 어떻게 바뀌는지 따라간다."""
from linked_list import LinkedList
from min_heap import MinHeap


def row(title, linked):
    front = linked.forward()
    back = linked.backward()
    same = front == back[::-1]
    print(f"{title:<12} 앞→뒤 {' '.join(front):<9} 뒤→앞 {' '.join(back):<9} 서로 역순: {same}")


def shape(heap):
    return " ".join(str(priority) for priority, _ in heap.items) or "(비어 있음)"


print("== 1. 연결 리스트")
linked = LinkedList()
nodes = [linked.push_back(name) for name in "ABCD"]
row("start", linked)
linked.remove(nodes[1])
row("remove B", linked)
linked.move_to_front(nodes[2])
row("front C", linked)

print("== 2. 힙에 넣는 순서: 5 1 9 3 8")
heap = MinHeap()
for priority in (5, 1, 9, 3, 8):
    heap.push(priority, "")
    print(f"push {priority} → 배열 [{shape(heap)}]")

print("== 3. 힙에서 꺼내는 순서")
order = []
while heap.size() > 0:
    priority, _ = heap.pop()
    order.append(str(priority))
    print(f"pop  {priority} → 배열 [{shape(heap)}]")
print("꺼낸 순서:", " ".join(order))
