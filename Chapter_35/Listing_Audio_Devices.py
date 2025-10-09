
import pyaudio

# This script initializes PyAudio and prints a list of all detected audio devices (microphones).
# This is necessary to find the index number of the device you want to listen through.

def list_audio_devices():
    """
    Prints a list of audio devices with their index, name, and max input channels.
    The user must identify the index of their preferred microphone.
    """
    # 1. Initialize PyAudio Object
    p = pyaudio.PyAudio()

    # Get the number of available devices
    info = p.get_host_api_info_by_index(0)
    numdevices = info.get('deviceCount')

    print("--- PyAudio Device List ---")
    print(f"Total Devices Detected: {numdevices}\n")

    # 2. Iterate through all devices
    for i in range(0, numdevices):
        device_info = p.get_device_info_by_host_api_device_index(0, i)
        
        # We are only interested in devices that can take input (microphones)
        max_input_channels = device_info.get('maxInputChannels')
        
        if max_input_channels > 0:
            print(f"[{i}] {device_info.get('name')}")
            print(f"    Max Input Channels: {max_input_channels}")
            print("-" * 30)
            
    # 3. Terminate PyAudio Object
    p.terminate()

if __name__ == '__main__':
    list_audio_devices()
