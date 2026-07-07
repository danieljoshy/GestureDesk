from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Global variable to cache the COM volume controller interface
_volume_interface = None

def _get_volume_interface():
    global _volume_interface
    if _volume_interface is None:
        try:
            # Initialize COM and get system speakers
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(
                IAudioEndpointVolume._iid_, CLSCTX_ALL, None
            )
            _volume_interface = cast(interface, POINTER(IAudioEndpointVolume))
        except Exception:
            # Fallback/stub if COM/audiodevices initialization fails
            _volume_interface = None
    return _volume_interface

def set_volume(percentage: float):
    """
    Sets the master system volume to a percentage between 0.0 and 100.0.
    """
    vol = _get_volume_interface()
    if vol is not None:
        try:
            # Clamp percentage between 0 and 100
            percentage = max(0.0, min(100.0, percentage))
            # Convert to scalar float [0.0, 1.0] for pycaw
            scalar = percentage / 100.0
            vol.SetMasterVolumeLevelScalar(scalar, None)
        except Exception:
            pass

def get_volume() -> float:
    """
    Returns the current master system volume as a percentage between 0.0 and 100.0.
    """
    vol = _get_volume_interface()
    if vol is not None:
        try:
            scalar = vol.GetMasterVolumeLevelScalar()
            return scalar * 100.0
        except Exception:
            return 0.0
    return 0.0
