---
title: Hello, blog! A test post with a neuron
date: 2026-12-13
summary: A first post that tests everything the blog can do - images, code boxes, LaTeX formulas, tables and more.
tags: [test, neuroscience]
---

This is a test post. It shows what you can write here: normal text, **bold**, *italic*, [links](https://github.com/0ahmadi), images, code, and LaTeX math.

## An image

Put your images in `assets/blog/` and add them like this. The text in quotes becomes the caption.

![A neuron](assets/LIF_img.png "A neuron (illustration). Images scale down to fit the page, also on phones.")

## Math with LaTeX

Inline math goes between single dollar signs: the membrane time constant is $\tau_m = 20\,\text{ms}$ and the resting voltage is $V_{\text{rest}} = -65\,\text{mV}$.

A big formula goes between double dollar signs. This is the leaky integrate-and-fire (LIF) neuron:

$$
\tau_m \frac{dV}{dt} = -\bigl(V - V_{\text{rest}}\bigr) + R_m I(t)
$$

When the voltage reaches the threshold, the neuron spikes and the voltage is reset:

$$
V(t) \ge V_{\text{th}} \;\Longrightarrow\; \begin{cases} \text{emit a spike} \\ V(t) \leftarrow V_{\text{reset}} \end{cases}
$$

For a constant input $I$, there is an exact solution. With $V_\infty = V_{\text{rest}} + R_m I$:

$$
\begin{aligned}
V(t) &= V_\infty + \bigl(V_{\text{rest}} - V_\infty\bigr)\, e^{-t/\tau_m} \\
t_{\text{spike}} &= \tau_m \ln \frac{V_\infty - V_{\text{rest}}}{V_\infty - V_{\text{th}}}
\end{aligned}
$$

## Code

Code goes in a box with a language label and a copy button. Here is a small simulation in Python:

```python
import numpy as np

# Parameters (time in ms, voltage in mV)
tau_m   = 20.0    # membrane time constant
v_rest  = -65.0   # resting potential
v_reset = -65.0   # potential right after a spike
v_th    = -50.0   # spike threshold
r_m     = 10.0    # membrane resistance (MOhm)
i_ext   = 2.0     # constant input current (nA)
dt      = 0.1     # time step
T       = 200.0   # total simulated time

steps  = int(T / dt)
v      = np.full(steps, v_rest)
spikes = []

for t in range(1, steps):
    dv = (-(v[t - 1] - v_rest) + r_m * i_ext) / tau_m
    v[t] = v[t - 1] + dt * dv
    if v[t] >= v_th:          # threshold crossed -> spike
        v[t] = v_reset        # reset
        spikes.append(t * dt)

print(f"{len(spikes)} spikes, first at {spikes[0]:.1f} ms")
```

And its output:

```text
7 spikes, first at 27.7 ms
```

This matches the formula above: $t_{\text{spike}} = 20 \ln 4 \approx 27.7\,\text{ms}$.

Shell commands work too, and inline code like `np.full(...)` looks like this:

```bash
python3 lif.py
```

You can also show the LaTeX source itself. Dollar signs inside code boxes are left alone:

```latex
Inline: $\tau_m = 20\,\text{ms}$

\begin{equation}
  \tau_m \frac{dV}{dt} = -(V - V_{\text{rest}}) + R_m I(t)
\end{equation}
```

## Other things

A list, a quote, and a table:

- Lists work.
  - Also nested ones.
- Prices like $5 and $10 stay normal text.

> A quote looks like this.

| Parameter | Symbol | Value |
| --- | :---: | ---: |
| Membrane time constant | $\tau_m$ | 20 ms |
| Threshold | $V_{\text{th}}$ | -50 mV |
| Reset | $V_{\text{reset}}$ | -65 mV |

That is everything. Delete this post (and its line in `posts.json`) when you are ready to write real ones.
