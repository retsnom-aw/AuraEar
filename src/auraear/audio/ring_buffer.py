import numpy as np


class AudioRingBuffer:
    """固定时长的实时音频环形缓冲区（单声道 float32）。"""

    def __init__(self, sample_rate: int = 16_000, window_seconds: float = 5.0) -> None:
        self.sample_rate = sample_rate
        self.capacity = int(sample_rate * window_seconds)
        self._buffer = np.zeros(self.capacity, dtype=np.float32)
        self._write_pos = 0
        self._size = 0

    @property
    def is_full(self) -> bool:
        return self._size == self.capacity

    def push(self, chunk: np.ndarray) -> None:
        """塞入一段新的音频波形，满员自动覆盖最老的数据。"""
        data = np.asarray(chunk, dtype=np.float32).reshape(-1)
        n = len(data)
        if n == 0:
            return

        # 边界保护：如果一次塞进来的音频比整个窗口还长，只留最后 capacity 个点
        if n >= self.capacity:
            self._buffer[:] = data[-self.capacity:]
            self._write_pos = 0
            self._size = self.capacity
            return

        
            # 还没满员，先算多少再写入
        space_to_end = self.capacity - self._write_pos
        if n <= space_to_end:
            self._buffer[self._write_pos : self._write_pos + n] = data
        else:
            self._buffer[self._write_pos :] = data[:space_to_end]
            self._buffer[: n - space_to_end] = data[space_to_end:]
        self._write_pos = (self._write_pos + n) % self.capacity
        self._size = min(self._size + n, self.capacity)
        

    def get_window(self) -> np.ndarray:
        """按时间从早到晚，返回当前缓冲区里的连续音频波形。"""
        if not self.is_full:
            return self._buffer[: self._size].copy()
        else:
            return np.concatenate((self._buffer[self._write_pos :], self._buffer[: self._write_pos]))
       