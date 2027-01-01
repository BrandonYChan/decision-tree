from dataclasses import dataclass

@dataclass
class Node:
    id:int
    pid:int|None
    data:dict|None

class Tree:    
    def __init__(self) -> None:
        self.nodes:list[Node] = []
    
    def add_node(self, node:Node) -> bool:
        did_add_node = False
        if(not self._is_id_taken(node.id)):
            self.nodes.append(node)
            did_add_node = True
        return did_add_node
    
    def _is_id_taken(self, id:int) -> bool:
        id_taken = False
        for node in self.nodes:
            if node.id == id:
                id_taken = True
        return id_taken
    
    def get_node(self, id:int) -> Node|None:
        node = None
        for n in self.nodes:
            if n.id == id:
                node = n
        return node
