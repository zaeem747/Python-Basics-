import time
import ctypes

# Windows constants
DMDO_DEFAULT = 0
DMDO_90 = 1
DMDO_180 = 2
DMDO_270 = 3

# Mapping for rotation angles
rotation_map = {
    0: DMDO_DEFAULT,
    90: DMDO_90,
    180: DMDO_180,
    270: DMDO_270
}

def rotate_screen(angle):
    angle_const = rotation_map.get(angle, DMDO_DEFAULT)
    user32 = ctypes.windll.user32
    dm = ctypes.create_string_buffer(156)
    ctypes.memset(dm, 0, 156)
    ctypes.memmove(dm, b"DISPLAY", 7)
    dm_fields = ctypes.cast(dm, ctypes.POINTER(ctypes.c_long * 39))
    dm_fields.contents[0] = 156
    dm_fields.contents[5] = 0x80  # DM_DISPLAYORIENTATION
    dm_fields.contents[38] = angle_const  # Orientation field
    user32.ChangeDisplaySettingsA(dm, 0)

angles = [0, 90, 180, 270]

for i in range(12):
    time.sleep(1)
    rotate_screen(angles[i % 4])
