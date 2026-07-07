import time

class FPSCalculator:
    def __init__(self, buffer_size: int = 15):
        """
        Calculates moving average FPS using high-precision timers.
        
        Args:
            buffer_size: Number of frames to use in the rolling average.
        """
        self.buffer_size = buffer_size
        self.frame_times = []

    def update(self):
        """Records the timestamp of the current frame."""
        self.frame_times.append(time.perf_counter())
        if len(self.frame_times) > self.buffer_size:
            self.frame_times.pop(0)

    def get_fps(self) -> float:
        """
        Calculates and returns the rolling frames-per-second.
        """
        if len(self.frame_times) < 2:
            return 0.0
        total_time = self.frame_times[-1] - self.frame_times[0]
        if total_time <= 0:
            return 0.0
        return (len(self.frame_times) - 1) / total_time
