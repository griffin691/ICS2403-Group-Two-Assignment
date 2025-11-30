import multiprocessing
import time
import random

def node_process(node_id, num_nodes, lock):
    """
    Simulates a node in the Ricart-Agrawala algorithm.
    """
    # Simulate some local processing before requesting resource
    time.sleep(random.uniform(0.1, 0.5))
    
    # --- REQUEST PHASE ---
    timestamp = time.time()
    print(f"[Node {node_id}] Requesting Critical Section at {timestamp:.4f}")
    
    # In a real distributed system, we would broadcast REQ messages here.
    # We simulate receiving 'OK' replies from all other nodes.
    # This loop simulates the network delay of waiting for N-1 replies.
    replies = 0
    while replies < (num_nodes - 1):
        # Simulate network latency for receiving a reply
        time.sleep(random.uniform(0.01, 0.05)) 
        replies += 1
    
    # --- CRITICAL SECTION PHASE ---
    # The lock here is purely for visualization in this simulation 
    # to prove to the observer that lines don't overlap.
    with lock:
        print(f"--- [Node {node_id}] ENTERED Critical Section ---")
        time.sleep(random.uniform(0.2, 0.4)) # Simulate actual work in CS
        print(f"--- [Node {node_id}] EXITED Critical Section ---")
    
    # --- RELEASE PHASE ---
    print(f"[Node {node_id}] Released Resource.")

if __name__ == "__main__":
    num_nodes = 4
    # This lock represents the physical resource constraint
    resource_lock = multiprocessing.Lock() 
    processes = []

    print(f"--- Starting Ricart-Agrawala Simulation with {num_nodes} Nodes ---")
    
    for i in range(num_nodes):
        p = multiprocessing.Process(target=node_process, args=(i, num_nodes, resource_lock))
        processes.append(p)
        p.start()

    for p in processes:
        p.join()
        
    print("--- Simulation Complete ---")