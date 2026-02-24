import streamlit as st
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

st.title("Leaky Integrator Tank Analogy")

# Parameters
alpha = st.slider("Leak coefficient (alpha)", 0.01, 0.5, 0.1, 0.01)
steps = st.slider("Simulation steps", 10, 300, 100)
y_max = st.slider("Max level (saturation)", 1.0, 10.0, 5.0)

# First input
start1 = st.slider("Start of input 1", 0, steps, 20)
duration1 = st.slider("Duration of input 1", 1, steps - start1, 20)
amp1 = st.slider("Amplitude of input 1", 0.0, 10.0, 5.0)

# Second input
start2 = st.slider("Start of input 2", 0, steps, 60)
duration2 = st.slider("Duration of input 2", 1, steps - start2, 20)
amp2 = st.slider("Amplitude of input 2", 0.0, 10.0, 5.0)

# Simulation
y = 0.0
history = []

for t in range(steps):
    I1 = amp1 if start1 <= t < start1 + duration1 else 0.0
    I2 = amp2 if start2 <= t < start2 + duration2 else 0.0
    I_t = I1 + I2
    y = (1 - alpha) * y + alpha * I_t
    y = min(y, y_max)  # saturation
    history.append(y)

# Plot
fig, ax = plt.subplots()
ax.plot(history, label="Tank level (activation)")
ax.axhline(y_max, color="gray", linestyle="--", alpha=0.3, label="Max level")
ax.set_xlabel("Time (steps)")
ax.set_ylabel("Activation level")
ax.legend()
st.pyplot(fig)

st.markdown("""
#### The tank fills with each input (inlet hose).  
#### When inputs overlap, the activation level rises higher, but never exceeds the max level (saturation).  
#### The outlet represents the leak, causing decay when no input is present.  
""")

# Load illustrative image with PIL
img = Image.open("./images/water_tank.png").convert("RGB")
st.image(img)
st.markdown("""
#### Water tank analogy for leaky integrators  
""")