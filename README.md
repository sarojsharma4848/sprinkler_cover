# Sprinkler Cover (CMPT360 Algorithm Design Project, Option 4)

## Problem
Orange trees, cacti and sprinklers are placed along a line.
Sprinkler i sits at position S[i] with radius R[i] and waters
every point from S[i] - R[i] to S[i] + R[i], ends included.

Goal: choose a set of sprinklers so that every orange tree is
watered, while watering as few cacti as possible.

## Example
O = {2, 11}, C = {4, 8, 14}, S = {3, 7, 12}, R = {2, 2, 1}

Answer: turn on the sprinklers at 3 and 12. Both orange trees
are watered and only the cactus at 4 gets wet.

## Planned files
- `baseline.py`: simple exact algorithm (try every subset)
- `fasterAlgo.py`: faster algorithm
- `README.md`: how to run the code

## Status
Project set up. No code yet.