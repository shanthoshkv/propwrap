---
title: 'propwrap: SI-native thermochemistry and first-cut sizing for liquid bipropellant rockets'
date: 23 November 2026
authors:
  - given-names: Shanthosh
    surname: K V
    affiliation: '1'
affiliations:
  - name: RV College of Engineering, Bengaluru, India
    index: 1
bibliography: paper.bib
---

# Summary

Choosing a fuel and oxidizer is the first and most consequential decision in liquid-rocket design. It fixes the achievable specific impulse, exhaust velocity, tank volume and combustion temperature, and every later design step inherits it. The standard tool for these calculations is NASA's Chemical Equilibrium with Applications (CEA) program [@gordon1994; @mcbride1996], which computes the equilibrium composition and ideal performance of a propellant combination. CEA is accurate but awkward to use inside a modern analysis workflow: inputs are text decks, outputs are parsed text, and results mix English and SI units.

`propwrap` is a Python library that wraps CEA, reached through RocketCEA [@rocketcea], behind a small typed API. A user names a fuel and an oxidizer, asks for a single operating point or a sweep, and receives structured results in SI units. The library also provides mixture-ratio and chamber-pressure sweeps, propellant blends, comparison of different propellant systems, first-cut engine sizing from thrust, and altitude and throttle tables. Optional cross-checks use Cantera [@cantera]. A command-line interface and opt-in plotting are included.

# Statement of need

Propellant selection studies are a routine part of propulsion coursework, preliminary design and research. In practice they are often done with one-off CEA scripts and spreadsheets. Three problems recur:

1. **Unit leakage.** CEA and RocketCEA report pressures in psia, temperatures in Rankine, and velocities in ft/s. Mixing these with SI values in downstream calculations produces silent errors that are hard to detect, because the numbers remain plausible.
2. **Unfair comparisons.** Comparing propellants at the same oxidizer-to-fuel ratio (O/F) penalizes systems whose optimum lies elsewhere. A fair trade evaluates each propellant pair at its own optimum O/F, and, for volume-limited vehicles, uses density impulse rather than specific impulse alone [@sutton2017].
3. **Unstructured, unrepeatable results.** Parsed strings and dictionaries are hard to validate, store, or hand to another tool, and repeated CEA runs are slow when sweeping.

`propwrap` addresses these by making SI the only public unit system (specific impulse stays in seconds, as is standard, alongside exhaust velocity in m/s), returning validated Pydantic models, caching results in a local SQLite database, and implementing the optimum-O/F trade as a first-class operation. The intended users are students and engineers who need correct, reproducible propellant numbers quickly, and developers of larger propulsion tools that need a trustworthy propellant backend.

# State of the field

NASA distributes CEA as a Fortran program and as a web interface. RocketCEA [@rocketcea] wraps the Fortran code for Python and exposes performance calls, but it keeps CEA's unit conventions and returns unstructured values. Cantera [@cantera] is a general chemical-kinetics and thermodynamics toolkit that can compute equilibrium and frozen states, but it does not provide a rocket-performance workflow or a rocket-specific propellant database.

We chose to build on RocketCEA rather than contribute to it. Its scope is intentionally a thin interface to CEA, whereas `propwrap` adds a separate layer: unit policy, data models, caching, trade logic, blends, sizing and a command-line interface. `propwrap` does not reimplement CEA chemistry. It depends on RocketCEA for all thermochemical calculations, which keeps its numerical results tied to the accepted reference.

# Software design

The package has four layers.

**Backends.** `cea_backend` is the only module that talks to RocketCEA. It converts SI inputs to CEA's units, calls CEA for both shifting-equilibrium and frozen-composition expansion, and converts results back. `cantera_backend` is optional and computes a frozen-flow cross-check of the isentropic exponent over the major species.

**Models.** Results are Pydantic objects (`PerformanceResult`, `SweepResult`, `TradeResult`, `EngineCase`) with explicit units in field names and readable text output. Validation at construction rejects non-physical inputs early, and a shared error helper reports missing optional dependencies with the install command needed.

**Workflows.** `Mixture` is the central object: it evaluates a point at a given O/F, chamber pressure and expansion ratio, scans O/F or chamber pressure, and computes density impulse. `compare_propellants` evaluates several pairs at each pair's own optimum O/F. An `engine` module provides first-cut thrust sizing, ambient-pressure performance from the US Standard Atmosphere 1976, and throttle tables. A registry holds built-in propellants and user-defined fuels, oxidizers and multi-component blends.

**Interfaces.** A command-line interface exposes the same operations. Plotting is opt-in and lazily imported, so the core install stays light.

Two design trade-offs are deliberate. First, `propwrap` reports ideal one-dimensional theoretical performance only. Efficiency factors are applied by the user, and the library does not attempt nozzle contouring, injector, or cooling design, which keeps its scope small and its claims testable. Second, results are cached on disk keyed by their inputs, trading a small amount of disk state for fast repeated sweeps.

# Research impact statement

`propwrap` has been used by its author as the propellant-property and performance backend in personal propulsion-design projects, including a first-principles liquid-rocket-engine sizing tool and a turbopump design tool. TODO: name each project with a repository link, state which `propwrap` functions it calls, and give one concrete result (for example, a design point whose specific impulse and characteristic velocity came from `propwrap`).

Correctness is supported by a documented validation suite. Tests check that `propwrap` reproduces RocketCEA's published reference cases for LOX/LH$_2$ to machine precision, and verify physical identities such as $v_e = I_{sp}\, g_0$ and $C_F = v_e / c^*$ together with unit round-trips. The package is released on PyPI with versioned tags, a changelog, continuous integration and online documentation. TODO: add independent-use evidence if any exists, such as issues or pull requests from other users, course adoption, or citations.

# AI usage disclosure

Generative AI assistance was used in developing this software and its documentation. The tool was Claude (Anthropic), used through the Claude Code command-line agent. TODO: list exact model versions. It was used to draft and refactor parts of the library code, tests, command-line interface and documentation, and to draft this paper. The author reviewed and tested the generated code and text, verified the numerical results against RocketCEA and published references, and made the design and scope decisions described above. TODO: author to confirm this statement is accurate and complete.

# Acknowledgements

TODO: funding or institutional support, or state that there was none.

# References
