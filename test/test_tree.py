from src.decision_tree.tree import Node, Tree

ID1 = 1
ID2 = 2
NODES = [Node(ID1, None, {}), Node(ID2, ID1, {})]

def test_node() -> None:
    node = NODES[1]
    assert node.id == 2
    assert node.pid == 1
    assert node.data == {}
    
class TestTree:
    def test_add_node(self) -> None:
        tree = Tree()
        first_inserted = tree.add_node(NODES[0])
        second_inserted = tree.add_node(NODES[1])
        assert first_inserted == True
        assert second_inserted == True
        
    def test_get_node(self) -> None:
        tree = Tree()
        tree.add_node(NODES[0])
        node = tree.get_node(ID1)
        assert node == NODES[0]
        