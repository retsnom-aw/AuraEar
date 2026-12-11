import time
from collections import deque


def benchmark_lookup():
    """实验 1：在 5 万首歌里查找 5 千次 —— list O(N) vs set O(1)"""
    n_songs = 50_000
    song_list = [f"song_{i}" for i in range(n_songs)]
    song_set = set(song_list)  # 哈希表（和 dict 同底层）

    # 故意查靠近末尾或不存在的歌（最坏情况）
    queries = [f"song_{i}" for i in range(n_songs - 2500, n_songs + 2500)]

    t0 = time.perf_counter()
    hits_list = sum(1 for q in queries if q in song_list)
    t_list = time.perf_counter() - t0

    t0 = time.perf_counter()
    hits_set = sum(1 for q in queries if q in song_set)
    t_set = time.perf_counter() - t0

    print(f"[实验 1 · 曲库查找] 命中数一致: {hits_list == hits_set}")
    print(f"  list 逐个遍历 : {t_list:.4f} s")
    print(f"  set  哈希直达 : {t_set:.6f} s  (快了约 {t_list / t_set:,.0f} 倍！)\n")


def benchmark_sliding_window():
    """实验 2：定长滑动窗口吐旧纳新 —— list.pop(0) O(N) vs deque O(1)"""
    window_size = 50_000
    incoming_frames = 100_000

    # 写法 A：用普通 list 模拟滑动窗口（满员就 pop(0) 踢掉最老的）
    t0 = time.perf_counter()
    win_list = list(range(window_size))
    for frame in range(incoming_frames):
        win_list.pop(0)       # 每次都把后面 49,999 个元素整体往前挪一格！
        win_list.append(frame)
    t_list = time.perf_counter() - t0

    # 写法 B：用 deque(maxlen=...) 自动挤掉最老的
    t0 = time.perf_counter()
    win_deque = deque(range(window_size), maxlen=window_size)
    for frame in range(incoming_frames):
        win_deque.append(frame)  # 满员自动 O(1) 弹出头部
    t_deque = time.perf_counter() - t0

    print(f"[实验 2 · 滑动窗口] 最终窗口内容一致: {win_list == list(win_deque)}")
    print(f"  list.pop(0)  : {t_list:.4f} s")
    print(f"  deque maxlen : {t_deque:.6f} s  (快了约 {t_list / t_deque:,.0f} 倍！)")


if __name__ == "__main__":
    benchmark_lookup()
    benchmark_sliding_window()