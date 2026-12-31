---
tags:
  - photonics
  - optics
  - optical-communications
  - electronics
---

# Photonics

Photonics is the science and technology of generating, guiding, controlling,
transmitting, and detecting light. It uses light—rather than only electrical
current—as a way to carry information, measure the world, and deliver energy.

Photonics brings together optics, electromagnetism, quantum physics,
semiconductor engineering, materials science, and electronics. It ranges from
the laser pointer and the camera in a phone to the optical-fibre networks that
carry internet traffic and the photonic chips being developed for computing
and sensing.

![Overview of photonics: generating, guiding, manipulating, and detecting light](../images/photonics-overview.svg)

## 1. Light as an information carrier

Light has both wave-like and particle-like properties. In many photonic
systems, its wavelength, phase, amplitude, polarization, and timing can be
controlled to encode or process information.

Photons travel at the speed of light in vacuum and can carry very large
amounts of data when many optical channels are used together. In optical
fibres, light is guided through a glass core over long distances with low
signal loss. At the ends of a link, lasers and modulators convert electrical
data into optical signals, while photodetectors convert received light back
into electrical signals.

![Simplified optical communication link from transmitter to receiver](../images/optical-communication.svg)

## 2. The main building blocks

| Component | What it does |
| --- | --- |
| **Laser / LED** | Generates light at a chosen wavelength or range of wavelengths. |
| **Waveguide** | Constrains and guides light along a defined path, in a fibre or on a chip. |
| **Modulator** | Changes the light's amplitude, phase, frequency, or polarization to encode information. |
| **Coupler / splitter** | Transfers light between waveguides or divides it between paths. |
| **Filter / resonator** | Selects or stores particular wavelengths or optical modes. |
| **Amplifier** | Increases optical signal power without first converting the signal to an electrical one. |
| **Photodetector** | Converts incoming light into an electrical signal. |

These components can be assembled as separate optical elements or integrated
together on a small chip.

## 3. Photonic integrated circuits

A **photonic integrated circuit (PIC)** is a chip that combines multiple
optical functions. Its waveguides act like the connections between electronic
components, while couplers, splitters, resonators, modulators, and detectors
perform operations on the light.

![Conceptual photonic integrated circuit with waveguides and functional blocks](../images/photonic-integrated-circuit.svg)

PICs can be fabricated using several material platforms, including silicon,
silicon nitride, indium phosphide, lithium niobate, and glass. Each material
offers different strengths. Silicon is compatible with mature semiconductor
manufacturing processes; indium phosphide can provide active light sources
and amplifiers; silicon nitride offers low optical loss in many applications;
and lithium niobate is valued for its strong electro-optic properties.

### Silicon photonics

**Silicon photonics** uses semiconductor manufacturing techniques to build
optical components on silicon or silicon-on-insulator wafers. It is important
for high-bandwidth optical links in data centres and telecommunications, and
is being explored for optical interconnects between processors and
accelerators.

A silicon photonics chip does not automatically replace an electronic
processor. Its strength is moving, combining, filtering, or processing optical
signals. In many practical systems, photonic and electronic circuits work
together: electronics provide control and computation, while photonics moves
or manipulates data as light.

## 4. Major application areas

- **Telecommunications and data centres** — fibre-optic links, optical
  transceivers, wavelength-division multiplexing, and high-speed interconnects.
- **Sensing and metrology** — optical gyroscopes, interferometers, lidar,
  fibre sensors, precision timing, and spectroscopy.
- **Medicine and biology** — microscopy, optical coherence tomography,
  biomedical imaging, diagnostics, and laser surgery.
- **Manufacturing** — laser cutting, welding, drilling, marking, and additive
  manufacturing.
- **Displays and imaging** — cameras, image sensors, projectors, LEDs, and
  laser displays.
- **Quantum technologies** — single-photon sources, detectors, quantum
  communication, and photonic approaches to quantum information processing.
- **Computing and AI infrastructure** — optical interconnects and research
  into photonic accelerators and neuromorphic photonic systems.

## 5. Photonics and electronics

Photonics and electronics are complementary rather than competing fields.
Electrons are convenient for logic, memory, and control. Photons are
particularly useful for moving information over distance and for operations
that exploit interference, wavelength, or optical parallelism.

A practical system often converts between the two domains:

1. Electronics produce data and control a laser or modulator.
2. The optical transmitter encodes the data onto light.
3. A waveguide or fibre carries the optical signal.
4. A photodetector converts the received light into an electrical signal.
5. Electronics process the recovered data.

The conversions and interfaces are important engineering challenges. Optical
systems also have their own constraints, including insertion loss, coupling
efficiency, dispersion, polarization, noise, thermal sensitivity, and
fabrication tolerances.

## 6. Important concepts to explore

- **Optics** — reflection, refraction, diffraction, interference, and imaging.
- **Laser physics** — stimulated emission, resonators, linewidth, and coherence.
- **Fibre optics** — total internal reflection, modes, attenuation, and dispersion.
- **Waveguides** — guided modes, effective refractive index, and coupling.
- **Integrated photonics** — PIC architectures, fabrication, and packaging.
- **Nonlinear optics** — frequency conversion, harmonic generation, and
  parametric processes.
- **Nanophotonics** — light interacting with structures at or below its
  wavelength scale.
- **Quantum photonics** — single photons, entanglement, and quantum optical
  devices.

## Further reading

- [European Commission: Photonics](https://digital-strategy.ec.europa.eu/en/policies/photonics)
- [NIST: Integrated Photonics](https://www.nist.gov/programs-projects/integrated-photonics)
- [NIST: Integrated Photonic Circuits and On-Chip Laser](https://www.nist.gov/noac/technology/quantum-optics-and-radiometry/integrated-photonic-circuits-and-chip-laser)
- [Ghent University – imec: Silicon Photonics short course](https://www.photonics.intec.ugent.be/download/pub_5068.pdf)
- [IEEE: Photonics](https://technav.ieee.org/area/photonics/)
