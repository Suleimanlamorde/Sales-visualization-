#!/usr/bin/env python3
"""
Task 3: Sales Data Visualization with Matplotlib

Author: Suleiman Abubakar Abdullahi
Date: 2025-09-17

Description:
    This script reads company sales data from 'company_sales_data.csv' and:
    1. Plots the total profit of all months as a line plot.
    2. Plots bathing soap and facewash sales as two subplots.
"""

import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv("company_sales_data.csv")

# --------------------------
# Exercise 1: Total Profit Line Plot
# --------------------------
plt.figure(figsize=(8, 5))
plt.plot(
    data["month_number"],
    data["total_profit"],
    marker='o',
    linestyle='-',
    color='tab:blue'
)
plt.title("Company Total Profit Per Month")
plt.xlabel("Month Number")
plt.ylabel("Total Profit")
plt.grid(True)
plt.xticks(data["month_number"])
plt.tight_layout()
plt.show()

# --------------------------
# Exercise 2: Bathing Soap & Facewash Subplots
# --------------------------
plt.figure(figsize=(10, 6))

# Bathing soap subplot
plt.subplot(2, 1, 1)
plt.plot(
    data["month_number"],
    data["bathingsoap"],
    marker='o',
    color='tab:green'
)
plt.title("Bathing Soap Sales Data")
plt.ylabel("Sales Units")
plt.grid(True)
plt.xticks(data["month_number"])

# Facewash subplot
plt.subplot(2, 1, 2)
plt.plot(
    data["month_number"],
    data["facewash"],
    marker='o',
    color='tab:orange'
)
plt.title("Facewash Sales Data")
plt.xlabel("Month Number")
plt.ylabel("Sales Units")
plt.grid(True)
plt.xticks(data["month_number"])

plt.tight_layout()
plt.show()
