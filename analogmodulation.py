import numpy as np
import matplotlib.pyplot as plt

# Time vector
t = np.arange(0, 1, 0.001)

# ---------------- Amplitude Modulation -----------------
print("Amplitude Modulation")
am = float(input("Enter message amplitude: "))
fm = float(input("Enter message frequency: "))
ac = float(input("Enter carrier amplitude: "))
fc = float(input("Enter carrier frequency: "))

m = am * np.sin(2 * np.pi * fm * t)
c = ac * np.sin(2 * np.pi * fc * t)
x = m * c
modulated = x + (ac * c)

plt.figure(figsize=(10, 8))
plt.subplot(3, 1, 1)
plt.plot(t, m, 'r')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Message Signal m(t)")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, c, 'k')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Carrier Signal c(t)")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, modulated, 'b')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Amplitude Modulated Signal")
plt.grid(True)

plt.tight_layout()
plt.show()


# ---------------- Frequency Modulation -----------------
print("\nFrequency Modulation")
vm = 5  # message amplitude
vc = 5  # carrier amplitude
fm = 10  # message frequency
fc = 100  # carrier frequency
m_index = 25  # modulation index

msg = vm * np.sin(2 * np.pi * fm * t)

plt.figure(figsize=(10, 8))
plt.subplot(3, 1, 1)
plt.plot(t, msg, 'r')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Message Signal m(t)")
plt.grid(True)

carrier = vc * np.sin(2 * np.pi * fc * t)
plt.subplot(3, 1, 2)
plt.plot(t, carrier, 'k')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Carrier Signal c(t)")
plt.grid(True)

y = vc * np.cos(2 * np.pi * fc * t + m_index * np.sin(2 * np.pi * fm * t))
plt.subplot(3, 1, 3)
plt.plot(t, y, 'b')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Frequency Modulated Signal")
plt.grid(True)

plt.tight_layout()
plt.show()


# ---------------- Phase Modulation -----------------
print("\nPhase Modulation")
vm = 5  # message amplitude
vc = 5  # carrier amplitude
fm = 10  # message frequency
fc = 100  # carrier frequency
m_index = 10  # modulation index

msg = vm * np.sin(2 * np.pi * fm * t)

plt.figure(figsize=(10, 8))
plt.subplot(3, 1, 1)
plt.plot(t, msg, 'r')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Message Signal")
plt.grid(True)

carrier = vc * np.sin(2 * np.pi * fc * t)
plt.subplot(3, 1, 2)
plt.plot(t, carrier, 'k')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Carrier Signal")
plt.grid(True)

y = vc * np.cos((2 * np.pi * fc * t) + m_index * msg)
plt.subplot(3, 1, 3)
plt.plot(t, y, 'b')
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.title("Phase Modulated Signal")
plt.grid(True)

plt.tight_layout()
plt.show()
