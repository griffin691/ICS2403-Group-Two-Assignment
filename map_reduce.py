from collections import defaultdict
import multiprocessing
import time

def mapper(text_chunk):
    """
    Map Phase: Takes a chunk of text and emits (word, 1) pairs.
    """
    output = []
    # Simple tokenization
    for word in text_chunk.split():
        clean_word = word.strip(".,!?;:\"").lower()
        if clean_word:
            output.append((clean_word, 1))
    return output

def reducer(item):
    """
    Reduce Phase: Takes a word and a list of counts, returns (word, total).
    """
    word, counts = item
    return (word, sum(counts))

def map_reduce_engine(data, num_mappers=2):
    print(f"--- Starting MapReduce with {num_mappers} Mappers ---")
    
    # 1. Split Data (Input Splitting)
    chunk_size = len(data) // num_mappers
    chunks = [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)]

    # 2. Map Phase (Parallel Execution)
    # We use a Pool to simulate distinct worker nodes processing data
    with multiprocessing.Pool(num_mappers) as pool:
        map_results = pool.map(mapper, chunks)
    
    print("Map phase complete. Beginning Shuffle...")

    # 3. Shuffle Phase (Sort and Group)
    # Aggregates all "1"s for the same word into a list
    shuffled_data = defaultdict(list)
    for result in map_results:
        for word, count in result:
            shuffled_data[word].append(count)

    # 4. Reduce Phase (Aggregation)
    reduce_input = list(shuffled_data.items())
    # This is typically parallelized too, but simple map() works for simulation
    results = dict(map(reducer, reduce_input))
    
    return results

if __name__ == "__main__":
    # Sample Telecom Log Data (Simulated)
    input_text = """
    Error in base station alpha. Connection timeout in sector three.
    Base station alpha reports high latency. User connection drops in sector three.
    Signal strength low. Error in routing table.
    """
    
    start_time = time.time()
    result = map_reduce_engine(input_text, num_mappers=3)
    end_time = time.time()
    
    print("\n--- MapReduce Results ---")
    for word, count in result.items():
        print(f"{word}: {count}")
        
    print(f"\nTotal Execution Time: {end_time - start_time:.5f} seconds")