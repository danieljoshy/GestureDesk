import time

class CooldownManager:
    def __init__(self, duration: float):
        """
        Manages trigger cooldown tracking based on system epoch timestamps.
        
        Args:
            duration: Cooldown lockout period in seconds.
        """
        self.duration = duration
        self.last_trigger_time = 0.0

    def trigger(self) -> bool:
        """
        Attempts to trigger an action. Updates the state and returns True
        if the cooldown period has expired, otherwise returns False.
        """
        current_time = time.time()
        if current_time - self.last_trigger_time >= self.duration:
            self.last_trigger_time = current_time
            return True
        return False

    def is_cooling_down(self) -> bool:
        """
        Returns True if the action is currently locked out by cooldown.
        """
        return time.time() - self.last_trigger_time < self.duration

    def remaining_time(self) -> float:
        """
        Returns the remaining cooldown time of the action in seconds.
        """
        elapsed = time.time() - self.last_trigger_time
        return max(0.0, self.duration - elapsed)
