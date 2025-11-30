import random
import time

class ServerNode:
    def __init__(self, node_id):
        self.node_id = node_id
        self.current_load = 0

    def process_task(self, task_size):
        self.current_load += task_size
        # Simulate processing: wait time is proportional to load
        # In a real demo, we don't actually sleep for full duration to keep output fast
        time.sleep(0.01 * task_size) 
        self.current_load -= task_size

def round_robin_balancer(tasks, nodes):
    print("\n--- Strategy 1: Round Robin Balancing ---")
    start_time = time.time()
    
    for i, task in enumerate(tasks):
        node = nodes[i % len(nodes)] # Purely cyclic assignment
        print(f"Task {i} (Size {task}) -> Node {node.node_id}")
        node.process_task(task)
        
    duration = time.time() - start_time
    print(f"Round Robin Duration: {duration:.4f}s")

def least_connections_balancer(tasks, nodes):
    print("\n--- Strategy 2: Least Connections Balancing ---")
    start_time = time.time()
    
    for i, task in enumerate(tasks):
        # Intelligent assignment: Check state of all nodes
        target_node = min(nodes, key=lambda n: n.current_load)
        print(f"Task {i} (Size {task}) -> Node {target_node.node_id} (Load: {target_node.current_load})")
        target_node.process_task(task)
        
    duration = time.time() - start_time
    print(f"Least Connections Duration: {duration:.4f}s")

if __name__ == "__main__":
    # Setup environment
    num_servers = 3
    num_tasks = 10
    
    # Create random tasks (integer representing size/complexity)
    tasks = [random.randint(1, 5) for _ in range(num_tasks)] 
    print(f"Generated {num_tasks} tasks: {tasks}")

    # Run Round Robin
    nodes_rr = [ServerNode(i) for i in range(num_servers)]
    round_robin_balancer(tasks, nodes_rr)
    
    # Run Least Connections
    nodes_lc = [ServerNode(i) for i in range(num_servers)]
    least_connections_balancer(tasks, nodes_lc)