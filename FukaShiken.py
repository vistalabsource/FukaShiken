import argparse
import os
import time
from multiprocessing import Pool, freeze_support
from mpmath import mp

try:
    import cpuinfo
except ModuleNotFoundError:
    cpuinfo = None

MAX_MP_DPS = 5000
DEFAULT_ITERATION_DIVISOR = 1_000_000
MAX_ITERATIONS = 1000

def single_cpu(num_length, iterations=None):
    num_length = max(1, int(num_length))
    mp.dps = min(num_length, MAX_MP_DPS)
    pi_sq = mp.pi * mp.pi

    if iterations is None:
        iterations = max(1, min(num_length // DEFAULT_ITERATION_DIVISOR, MAX_ITERATIONS))
    else:
        iterations = max(0, int(iterations))

    result = mp.mpf(0)
    for _ in range(iterations):
        result += pi_sq

    return result


def multi_cpu(num_length):
    cores = os.cpu_count() or 1
    total_iterations = max(1, num_length // 15)
    base_iterations, remainder = divmod(total_iterations, cores)

    worker_args = [
        (num_length, base_iterations + (1 if i < remainder else 0))
        for i in range(cores)
    ]

    with Pool(processes=cores) as pool:
        pool.starmap(single_cpu, worker_args)


def show_cpu_info():
    print("負荷試験 version 1.0.0\n")

    if cpuinfo is not None:
        cpu_info = cpuinfo.get_cpu_info()
        cpu_name = cpu_info.get("brand_raw", "Unknown CPU")
        cpu_count = cpu_info.get("count", os.cpu_count() or 1)
    else:
        cpu_name = "不明"
        cpu_count = os.cpu_count() or 1

    print("==========")
    print(f"CPU       : {cpu_name}")
    print(f"スレッド数: {cpu_count}")
    print("==========\n")

    input("Enterで開始...\n")
        
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="CPUベンチマークツール（円周率）")
    
    parser.add_argument("--digit", "-d", type=int, default=100000000, help="桁数を指定します。（指定なしの場合は１億桁）")
    
    args = parser.parse_args()
    
    freeze_support()
    show_cpu_info()

    print("シングルコア処理開始...")
    
    start = time.perf_counter()
    single_cpu(args.digit)
    end = time.perf_counter()
    
    result = end - start
    
    print(f"    -> 処理時間: {result:.2f}秒\n")
    
    print("マルチコア処理開始...")
    
    m_start = time.perf_counter()
    multi_cpu(args.digit)
    m_end = time.perf_counter()
    
    m_result = m_end - m_start
    
    print(f"    -> マルチコア処理時間: {m_result:.2f}秒\n")
    
    # 結果を表示
    single_score = max(0, 50 - result)
    multi_score = max(0, 50 - m_result)
    
    print("==== 結果 ====")
    print(f"    シングル: {int(single_score)} / 50")
    print(f"    マルチ  : {int(multi_score)} / 50\n")
    
    print(f"    スコア  : {int(multi_score + single_score)} / 100")
        
    
    
    input("\nEnterで終了...")
    
    
