import multiprocessing
import time
import math

def process_chunk(chunk_data):

    process_id = multiprocessing.current_process().name
    results = []
    
    print(f"[{process_id}] Memproses data: {chunk_data}")
    
    for number in chunk_data:
        time.sleep(0.1)  
        result = math.sqrt(number)
        results.append(result)
    
    print(f"[{process_id}] Hasil: {[round(r, 2) for r in results]}")
    return results


def sequential_processing(data):

    print("\n=== SEQUENTIAL PROCESSING ===")
    start = time.time()
    
    results = process_chunk(data)
    
    elapsed = time.time() - start
    print(f"Waktu Sequential: {elapsed:.2f} detik")
    return results, elapsed


def parallel_processing(data, num_processes=4):
  
    print(f"\n=== DATA PARALLELISM ({num_processes} Processes) ===")
    start = time.time()
    
    chunk_size = len(data) // num_processes
    chunks = [data[i:i+chunk_size] for i in range(0, len(data), chunk_size)]
    
    print(f"Data dibagi menjadi {len(chunks)} chunk:")
    for i, chunk in enumerate(chunks):
        print(f"  Chunk {i+1}: {chunk}")
    
    with multiprocessing.Pool(processes=num_processes) as pool:
        results = pool.map(process_chunk, chunks)
    
    flat_results = [item for sublist in results for item in sublist]
    
    elapsed = time.time() - start
    print(f"\nWaktu Parallel: {elapsed:.2f} detik")
    return flat_results, elapsed


if __name__ == "__main__":
    data = [i**2 for i in range(1, 17)]  
    print(f"Dataset (16 elemen): {data}")
    
    seq_results, seq_time = sequential_processing(data)
    
    par_results, par_time = parallel_processing(data, num_processes=4)
    
    print("\n=== PERBANDINGAN ===")
    print(f"Sequential : {seq_time:.2f} detik")
    print(f"Parallel   : {par_time:.2f} detik")
    print(f"Speedup    : {seq_time/par_time:.2f}x lebih cepat")
    print(f"\nHasil sama? {sorted(seq_results) == sorted(par_results)}")