import time
import os
import cpuinfo
import math


from multiprocessing import Pool, freeze_support

def single_cpu(_=None):
    x = 0 
    
    for _ in range(100000000):
        x += math.pi ** math.pi
    
def multi_cpu():
    cores = os.cpu_count() or 1
    
    # CPUのコア数分回す
    with Pool(processes=cores) as pool:
        pool.map(single_cpu, range(cores))


def show_cpu_info():
    print("負荷試験 version 1.0.0\n")

    cpu_info = cpuinfo.get_cpu_info()
    
    print("==========")
    print(f"CPU       : {cpu_info['brand_raw']}")
    print(f"スレッド数: {cpu_info['count']}")
    print("==========\n")

    input("Enterで開始...\n")
        
if __name__ == '__main__':
    freeze_support()
    show_cpu_info()

    print("シングルコア処理開始...")
    
    start = time.perf_counter()
    single_cpu()
    end = time.perf_counter()
    
    result = end - start
    
    print(f"    -> 処理時間: {result:.2f}秒\n")
    
    print("マルチコア処理開始...")
    
    m_start = time.perf_counter()
    multi_cpu()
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
    
    if int(multi_score + single_score) >= 100:
        print("    評価: S")
    elif int(multi_score + single_score) >= 80:
        print("    評価: A")
    elif int(multi_score + single_score) >= 60:
        print("    評価: B")
    elif int(multi_score + single_score) >= 40:
        print("    評価: C")
    else:
        print("    評価: D")
        
    
    
    input("\nEnterで終了...")
    
    
