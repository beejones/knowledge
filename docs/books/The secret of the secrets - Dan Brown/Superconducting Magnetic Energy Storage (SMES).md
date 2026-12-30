---
tags:
  - dan-brown
  - the-secret-of-secrets
  - smes
  - superconductivity
  - energy-storage
  - electrical-engineering
---

**Superconducting Magnetic Energy Storage (SMES)** is a technology that stores electricity directly in a magnetic field, using a coil made from superconducting material.

What makes it remarkable is that it can release enormous amounts of electrical power almost instantaneously, with very little energy lost in the superconducting coil.

Unlike batteries, which store energy chemically, SMES stores energy electromagnetically.

## 1. How does it work?



Imagine a very large electromagnet.

Normally, when electricity flows through a copper coil, electrical resistance generates heat and wastes energy.

But certain materials become superconductors when cooled below a critical temperature.

In this state, they can conduct electrical current with zero DC electrical resistance.

The process works as follows:

**Step 1 – Cooling**

The superconducting coil is cooled to cryogenic temperatures, often around 4.2 Kelvin (-269°C) for conventional niobium-titanium superconductors.

**Step 2 – Charging**

An electrical current is introduced into the coil.

This current generates a powerful magnetic field around the coil.

**Step 3 – Storage**

The current circulates through the superconducting coil with practically no resistive losses.

The energy remains stored in the magnetic field.

**Step 4 – Discharging**

Power electronics control the current and convert the stored energy back into electricity for the grid or another application.

## 2. The mathematics behind it

The energy stored in the magnetic field is:

\[
E = \frac{1}{2}LI^2
\]

Where:

- \(E\) = stored energy in joules.
- \(L\) = inductance of the coil in henries.
- \(I\) = electrical current in amperes.

Notice that energy increases with the **square of the current**.

If you double the current, you quadruple the stored energy, assuming the coil's inductance remains constant.

This is why superconductors are so useful: they can carry very large currents without ordinary resistive heating.

## 3. What are the main applications?

SMES is particularly interesting when an application needs a very large amount of power for a short period.



### A. Electrical grid stabilisation

Electricity grids must maintain a stable frequency and voltage.

In Europe, the nominal grid frequency is 50 Hz.

Sudden changes in electricity production or consumption can destabilise the system.

SMES can respond extremely quickly:

- Inject electricity when supply temporarily drops.
- Absorb electricity when supply temporarily exceeds demand.
- Help damp electrical oscillations.
- Support voltage stability.

This could be particularly useful in grids with large amounts of intermittent wind and solar generation.

### B. Semiconductor manufacturing

Semiconductor factories are extremely sensitive to electrical disturbances.

Even a very short voltage interruption can damage production processes or cause expensive manufacturing downtime.

SMES can provide almost instantaneous backup power while conventional backup systems take over.

A Japanese semiconductor manufacturing installation has used a 10 MW SMES system designed for approximately one second of power delivery. [Springer](https://link.springer.com/chapter/10.1007/978-3-031-97755-8_5?utm_source=chatgpt.com)

### C. Renewable energy integration

Solar and wind production fluctuate.

SMES could absorb short-term fluctuations and release electricity when production suddenly drops.

However, it is important to understand that SMES is not particularly suitable for storing excess solar energy throughout the night.

Its strength is rapid, short-duration energy storage.

### D. Particle accelerators and scientific research

Large scientific facilities require enormous magnetic fields and carefully controlled electrical power.

Superconducting magnets are already essential in particle accelerators and fusion research.

SMES technology could also provide controlled high-power pulses for specialised research equipment.

### E. Military and aerospace applications

Potential applications include:

- Pulsed-power systems.
- High-energy radar systems.
- Electromagnetic launch technologies.
- Electrical power stabilisation in advanced aircraft.

These applications benefit from the ability to deliver substantial power very quickly.

---

## 4. How does SMES compare with batteries?

This is perhaps the most important comparison.

| Characteristic | SMES | Lithium-ion battery |
|---|---|---|
| Energy storage | Magnetic field | Chemical reactions |
| Response time | Milliseconds | Milliseconds to seconds |
| Round-trip efficiency | Potentially >90–95% | Typically 85–95% |
| Power density | Very high | High |
| Energy density | Low | High |
| Cycle life | Extremely high | Limited by degradation |
| Self-discharge | Low in coil, but cooling consumes energy | Gradual |
| Operating temperature | Cryogenic | Generally ambient-controlled |
| Cost | Currently high | Much lower |

Sources: [IEEE Technology Navigator](https://technav.ieee.org/topic/superconducting-magnetic-energy-storage/?utm_source=chatgpt.com)

The critical distinction is:

**SMES is excellent at delivering power. Batteries are much better at storing large quantities of energy for hours.**

A hybrid system combining SMES and batteries could therefore be interesting.

SMES handles sudden power fluctuations, while batteries provide longer-duration storage.

## 5. The biggest technical challenges

There are four major obstacles.

**1. Extreme cooling requirements**

Traditional superconductors require temperatures around 4 Kelvin.

Maintaining these temperatures requires specialised refrigeration equipment and energy.

High-temperature superconductors could help, although they still require substantial cooling.

**2. Cost**

Superconducting wire, cryogenic systems and magnetic shielding are expensive.

**3. Magnetic forces**

A powerful magnetic field creates enormous mechanical forces on the coil.

The supporting structure must withstand these forces safely.

**4. Limited energy capacity**

SMES systems can deliver huge amounts of power, but generally only for seconds or minutes.

This makes them unsuitable as a direct replacement for large battery installations or pumped-hydro storage. [NREL](https://www.nrel.gov/docs/fy21osti/76097.pdf?utm_source=chatgpt.com)


---

## 6. The future: High-temperature superconductors

This is where things become particularly interesting.

Traditional SMES systems use materials such as niobium-titanium (NbTi), requiring temperatures close to absolute zero.

Newer superconductors, such as REBCO (rare-earth barium copper oxide), can operate at substantially higher temperatures.

Depending on the design, they can operate in the approximate range of 20–77 Kelvin.

That could reduce refrigeration complexity and potentially improve the economics of SMES.

The European Energy Research Alliance has a dedicated research programme investigating higher-temperature superconductors and more economical SMES designs. [EERA Energy Storage](https://www.eera-energystorage.eu/about/sub-programmes/sp5-smes.html?utm_source=chatgpt.com)

## 7. My assessment: Could SMES become important?

I think SMES has a potentially valuable role, but probably not as a replacement for conventional energy storage.

Consider the future electricity grid:

- Solar and wind introduce production variability.
- Electric vehicles introduce additional demand fluctuations.
- AI data centres create enormous and rapidly changing electricity loads.
- Semiconductor factories require exceptionally stable power.
- Grid operators need increasingly sophisticated frequency and voltage control.

SMES could become an interesting component of the infrastructure that keeps these systems stable.

The most promising applications are probably **grid stabilisation, semiconductor manufacturing and specialised high-power industrial applications**.

### Further reading

- [IEEE Technology Navigator – SMES](https://technav.ieee.org/topic/superconducting-magnetic-energy-storage/?utm_source=chatgpt.com)
- [European Energy Research Alliance – SMES research](https://www.eera-energystorage.eu/about/sub-programmes/sp5-smes.html?utm_source=chatgpt.com)
- [Energy.nl – SMES technology assessment](https://energy.nl/data/superconducting-magnetic-energy-storage-smes-for-power-applications/?utm_source=chatgpt.com)

**One particularly interesting connection:** SMES and superconducting magnets are also relevant to nuclear fusion. Fusion reactors need extremely powerful magnetic fields to confine plasma. Although the magnets themselves are not necessarily energy-storage systems, the underlying superconducting technology is closely related.