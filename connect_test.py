from ctypes import *

# Load the WaveForms SDK library
dwf = cdll.LoadLibrary("/Library/Frameworks/dwf.framework/dwf")

# Print the SDK version
version = create_string_buffer(16)
dwf.FDwfGetVersion(version)
print("DWF version:", version.value.decode())

# Try to open the first AD3 it finds
hdwf = c_int()
dwf.FDwfDeviceOpen(c_int(-1), byref(hdwf))
print("Opened!" if hdwf.value != 0 else "Failed to open device")

# Release the device
dwf.FDwfDeviceCloseAll()