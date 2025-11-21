from collections import deque


class TreeNode:

    def __init__(self, value):
        self.value = value
        self.children = []

    def add_child(self, child_node):
        self.children.append(child_node)
def build_tree():

    #       A
    #     /   \
    #    B     C
    #   / \     \
    #  D   E     F

    a = TreeNode("A")
    b = TreeNode("B")
    c = TreeNode("C")
    d = TreeNode("D")
    e = TreeNode("E")
    f = TreeNode("F")

    a.add_child(b)
    a.add_child(c)

    b.add_child(d)
    b.add_child(e)

    c.add_child(f)

    return a
def depth_first_search(root):

    result = []

    def _dfs(node):
        if node is None:
            return

        result.append(node.value)

        for child in node.children:
            _dfs(child)

    _dfs(root)
    return result
def breadth_first_search(root):

    if root is None:
        return []

    result = []
    queue = deque()
    queue.append(root)

    while queue:
        node = queue.popleft()
        result.append(node.value)

        for child in node.children:
            queue.append(child)

    return result
def main():

    root = build_tree()

    dfs_order = depth_first_search(root)
    print("Обхід в глибину (DFS):")
    print(" -> ".join(dfs_order))

    bfs_order = breadth_first_search(root)
    print("Обхід в ширину (BFS):")
    print(" -> ".join(bfs_order))


if __name__ == "__main__":
    main()
