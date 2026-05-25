# Geospatial Grid Optimization for Electrical Network Restoration

## Project Overview

This project addresses a post-disaster scenario where several buildings have lost access to the electrical grid due to damaged infrastructure.

The goal is to design an **optimized reconnection strategy** that:
- Restores electricity to as many buildings as possible
- Minimizes total connection cost
- Maximizes shared infrastructure (line mutualization)
- Prioritizes the most cost-efficient reconnections

The solution combines **geospatial analysis, graph theory, and optimization techniques**.

---

## Problem Statement

Following severe weather damage, a city’s electrical distribution network has been disrupted.

We are provided with:
- Building locations (Shapefile)
- Electrical lines (Shapefile)
- Network structure with connection costs (CSV tree representation)

The challenge is to:
- Model the electrical network
- Prioritize reconnection of buildings
- Optimize cost and coverage
- Propose an efficient reconstruction plan

---

## Methodology

### 1. Geospatial Data Processing
- We Loaded and visualized shapefiles using qgis
- Extracted spatial relationships between buildings and network lines

### 2. Graph Modeling
- Represent the network as a graph:
  - Nodes → buildings / network points
  - Edges → possible electrical connections
  - Weights → cost of installation

### 3. Prioritization Strategy
A scoring function is defined to rank buildings based on:
- Connection cost
- Distance to network
- Potential for shared infrastructure

### 4. Optimization Strategy
- We Identified low-cost connection paths
- Maximized shared line usage
- Built a reconnection plan

