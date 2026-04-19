# ---
# jupyter:
#   jupytext:
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.4
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %% [markdown]
# # 00 — Setup Check
#
# 이 노트북은 학습 환경(numpy, matplotlib, robotics_lib)이 정상적으로 import되는지 확인합니다.

# %%
import sys

import matplotlib.pyplot as plt
import numpy as np

import robotics_lib

# %%
print(f"Python: {sys.version_info[:3]}")
print(f"numpy:  {np.__version__}")
print(f"matplotlib: {plt.matplotlib.__version__}")
print(f"robotics_lib: {robotics_lib.__version__}")

# %%
fig, ax = plt.subplots(figsize=(4, 4))
ax.plot([0, 1], [0, 1], label="hello robotics")
ax.set_aspect("equal")
ax.legend()
ax.set_title("Setup OK")
plt.show()
