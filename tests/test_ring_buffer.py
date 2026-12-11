import numpy as np

from auraear.audio.ring_buffer import AudioRingBuffer


def test_partial_fill_preserves_order():
    buf = AudioRingBuffer(sample_rate=6, window_seconds=1.0)
    buf.push(np.array([1, 2, 3, 4], dtype=np.float32))
    assert not buf.is_full
    assert np.array_equal(buf.get_window(), np.array([1, 2, 3, 4], dtype=np.float32))


def test_wrap_around_multiple_times():
    buf = AudioRingBuffer(sample_rate=6, window_seconds=1.0)
    buf.push(np.array([1, 2, 3, 4]))
    buf.push(np.array([5, 6, 7]))      # 第一次回绕
    assert buf.is_full
    assert np.array_equal(buf.get_window(), np.array([2, 3, 4, 5, 6, 7], dtype=np.float32))

    buf.push(np.array([8, 9, 10, 11])) # 第二次回绕
    assert np.array_equal(buf.get_window(), np.array([6, 7, 8, 9, 10, 11], dtype=np.float32))


def test_exact_capacity_fill():
    buf = AudioRingBuffer(sample_rate=4, window_seconds=1.0)
    buf.push(np.array([10, 20]))
    buf.push(np.array([30, 40]))       # 刚好满员，_write_pos 回到 0
    assert buf.is_full
    assert np.array_equal(buf.get_window(), np.array([10, 20, 30, 40], dtype=np.float32))


def test_oversized_chunk_keeps_latest():
    buf = AudioRingBuffer(sample_rate=4, window_seconds=1.0)
    buf.push(np.array([1, 2, 3, 4, 5, 6, 7]))
    assert buf.is_full
    assert np.array_equal(buf.get_window(), np.array([4, 5, 6, 7], dtype=np.float32))


def test_empty_push_and_copy_isolation():
    buf = AudioRingBuffer(sample_rate=4, window_seconds=1.0)
    buf.push(np.array([]))
    assert len(buf.get_window()) == 0

    buf.push(np.array([1, 2]))
    win = buf.get_window()
    win[0] = 999  # 故意篡改返回值，不应污染内部缓冲区
    assert np.array_equal(buf.get_window(), np.array([1, 2], dtype=np.float32))