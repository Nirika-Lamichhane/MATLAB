import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import square

# ----------- ASK Modulation -----------
fc = 100  # Carrier frequency
fp = 10   # Message frequency (square wave)
amp = 5   # Amplitude
t = np.arange(0, 1, 0.001)

# Carrier signal
x = amp * np.sin(2 * np.pi * fc * t)

# Message signal (square wave)
y = (amp / 2) * square(2 * np.pi * fp * t) + (amp / 2)

# ASK modulation
a_ask = x * y

plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, x)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Carrier')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, y)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Message')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, a_ask)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('ASK modulation')
plt.legend(['ASK'])
plt.grid(True)

plt.tight_layout()
plt.show()


# ----------- PSK Modulation -----------
fc = 40   # Carrier frequency
fm = 10   # Message frequency
amp = 5

# Carrier signal
x = amp * np.sin(2 * np.pi * fc * t)

# Message signal (square wave)
y = square(2 * np.pi * fm * t)

# PSK modulation: multiply carrier by message signal (+1 or -1)
a_psk = x * y

plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, x)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Carrier')
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, y)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Message')
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, a_psk)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('PSK modulation')
plt.legend(['PSK'])
plt.grid(True)

plt.tight_layout()
plt.show()


# ----------- FSK Modulation -----------
fc1 = 50  # Frequency 1
fc2 = 100 # Frequency 2
fp = 10   # Message frequency
amp = 5

# Carrier signals
c1 = (amp / 2) * np.sin(2 * np.pi * fc1 * t)
c2 = (amp / 2) * np.sin(2 * np.pi * fc2 * t)

# Message signal (square wave)
m = (amp / 2) * square(2 * np.pi * fp * t) + (amp / 2)

# FSK modulation: select c1 or c2 based on message
a_fsk = np.where(m == 0, c2, c1)

plt.figure(figsize=(10, 10))

plt.subplot(4, 1, 1)
plt.plot(t, c1)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Carrier1')
plt.grid(True)

plt.subplot(4, 1, 2)
plt.plot(t, c2)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Carrier2')
plt.grid(True)

plt.subplot(4, 1, 3)
plt.plot(t, m)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('Message')
plt.grid(True)

plt.subplot(4, 1, 4)
plt.plot(t, a_fsk)
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.title('FSK modulation')
plt.legend(['FSK'])
plt.grid(True)

plt.tight_layout()
plt.show()
