import hashlib
import datetime
import json

class Block:
    def __init__(self, index, data, timestamp, previous_hash):
        self.index = index
        self.data = data
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        value = str(self.index) + self.data + self.timestamp + self.previous_hash + str(self.nonce)
        return hashlib.sha256(value.encode()).hexdigest()

class Node:
    def __init__(self, node_name):
        self.node_name = node_name
        self.chain = []

    def create_genesis_block(self):
        genesis = Block(0, "Genesis", str(datetime.datetime.now()), "0")
        self.chain.append(genesis)

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, data):
        if len(self.chain) == 0:
            self.create_genesis_block()

        last_block = self.get_last_block()
        new_block = Block(len(self.chain), data, str(datetime.datetime.now()), last_block.hash)
        self.mine_block(new_block)
        self.chain.append(new_block)

    def mine_block(self, block):
        while not block.hash.startswith("0000"):
            block.nonce += 1
            block.hash = block.calculate_hash()

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            prev = self.chain[i - 1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != prev.hash:
                return False
        return True

    def get_chain_data(self):
        return [vars(block) for block in self.chain]

class Network:
    def __init__(self):
        self.nodes = []

    def register_node(self, node):
        self.nodes.append(node)

    def broadcast_block(self, data):
        for node in self.nodes:
            node.add_block(data)

    def verify_all_chains(self):
        results = {}
        for node in self.nodes:
            results[node.node_name] = node.is_chain_valid()
        return results

    def view_all_chains(self):
        for node in self.nodes:
            print("Node:", node.node_name)
            for b in node.chain:
                print("Index:", b.index, "Hash:", b.hash)
            print("--------------")

if __name__ == "__main__":
    net = Network()

    node1 = Node("Node-A")
    node2 = Node("Node-B")
    node3 = Node("Node-C")

    net.register_node(node1)
    net.register_node(node2)
    net.register_node(node3)

    net.broadcast_block("User A sent 5 BTC to User B")
    net.broadcast_block("User B sent 2 BTC to User C")

    net.view_all_chains()

    results = net.verify_all_chains()
    print("Chains Validity:", results)
