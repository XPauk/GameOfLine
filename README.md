Conway's Game of Life Simulator
===============================

A graphical implementation of Conway's Game of Life written in Python using Tkinter and NumPy.

This application allows users to explore and simulate cellular automata in an interactive environment. The simulator provides a graphical grid where cells can be activated manually or by placing predefined patterns. Users can observe how different structures evolve over time according to the classic Game of Life rules.

Features
========

- Interactive graphical user interface
- Start, stop, and reset simulations
- Adjustable simulation speed
- Random field generation
- Placement of predefined patterns
- Pattern rotation before placement
- Toroidal (wrap-around) world simulation
- Generation counter
- Support for various well-known Game of Life structures

Technologies
============

Python
Tkinter
NumPy

Usage
=====

Run the simulator with:
<pre>
  python gol.py
</pre>

Optionally specify the grid size:
<pre>
  python gol.py 50
</pre>

This starts the simulation with a 50×50 grid.

Purpose
=======

This project was created to visualize and experiment with Conway's Game of Life and demonstrate how complex behavior can emerge from a small set of simple rules.
