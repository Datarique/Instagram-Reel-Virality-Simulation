import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Instagram Reel Virality Simulation")

initial_views = st.slider("Initial Views", 10, 500, 100)
growth_rate = st.slider("Growth Rate", 0.1, 1.0, 0.4)
decay_rate = st.slider("Decay Rate", 0.1, 1.0, 0.5)

days = np.arange(0, 20, 1)

# Model
views = initial_views * np.exp((growth_rate - decay_rate) * days)

# Show data
st.subheader("Simulation Data")
for d, v in zip(days, views):
    st.write(f"Day {d}: Views = {int(v)}")

# Plot
fig, ax = plt.subplots()
ax.plot(days, views)
ax.set_title("Reel Virality Simulation")
ax.set_xlabel("Days")
ax.set_ylabel("Views")

st.pyplot(fig)