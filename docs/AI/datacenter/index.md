---
title: "Data centres in space"
description: "The emerging idea of moving solar-powered computing infrastructure into orbit, and the engineering and economic barriers."
tags:
  - astronomy
  - space-technology
  - data-centres
  - artificial-intelligence
  - satellite-constellations
---

# Data centres in space

This article belongs to the AI infrastructure section. For the larger astroengineering idea that motivates some long-term comparisons, see [Dyson swarm](../../astronomy/dyson-swarm/index.md). A practical orbital data-centre constellation is not itself a Dyson swarm: it is a limited computing infrastructure in orbit around Earth, not a star-scale energy-collection system.

A **space-based data centre** places computing hardware, storage, power systems and communications equipment on satellites or other orbital platforms. Instead of bringing all raw data to a ground facility, a spacecraft could process some of it in orbit and send the results to Earth or to other spacecraft.

The idea has gained attention because AI computing requires substantial electricity, cooling infrastructure and land. In suitable orbits, solar arrays can receive sunlight for much longer periods than ground-based panels, and orbital systems can process data close to where it is collected. However, the technology is still experimental. A satellite that successfully runs an AI workload is not the same thing as a commercially viable, large-scale orbital data centre.

## How an orbital data centre works

A proposed system combines several subsystems:

1. **Solar power:** large photovoltaic arrays convert sunlight into electrical power. Some orbital choices can provide near-continuous sunlight, although eclipses, orientation and orbital constraints still matter.
2. **Compute hardware:** processors, memory and storage run AI inference, training or other workloads. The electronics must tolerate launch vibration, vacuum, radiation and large temperature swings.
3. **Thermal control:** heat is moved away from chips using thermal straps or heat pipes and then radiated from large radiator panels. There is no air in space to carry heat away by convection.
4. **Networking:** radio links connect satellites to ground stations; optical laser links can connect satellites to one another at high data rates when pointing and tracking are sufficiently precise.
5. **Autonomous operations:** software handles navigation, collision avoidance, workload placement, fault detection, power management and end-of-life disposal, because routine hands-on maintenance is difficult or impossible.

The likely early use cases are not necessarily replacing terrestrial hyperscale data centres. Processing Earth-observation data close to the sensor, running inference on space-generated data, and handling workloads that tolerate intermittent links may be more practical first steps than moving latency-sensitive cloud services or all AI training into orbit.

## Google: Project Suncatcher

Google announced **Project Suncatcher** in November 2025 as a research programme exploring whether interconnected, solar-powered satellites carrying its Tensor Processing Units (TPUs) could provide scalable machine-learning compute in space. Its published concept uses satellite clusters and free-space optical links. Google's early analysis argues that solar panels in suitable low-Earth orbits could receive substantially more sunlight per year than panels at mid-latitudes on Earth, but that is a potential advantage, not a complete cost or efficiency comparison.

The programme has progressed from concept to flight testing:

- **1 October 2026:** Google reported that its prototype satellite, built with Planet and launched on SpaceX's Transporter-18 rideshare mission, was in orbit and had established contact. The mission was designed to gather data on hardware performance under launch loads, radiation and thermal conditions.
- **30 October 2026:** Google reported receiving its first AI response from a data-centre-class TPU in orbit. The prototype ran Google's Gemma 4 open model and returned a response through a ground-station pass.
- **Next milestone:** Google says it plans to test two interconnected satellites in 2027, including the high-bandwidth optical links needed for distributed workloads.

These are meaningful experimental milestones: hardware has operated in orbit and executed an AI task. They do **not** yet demonstrate a large, continuously operating orbital data centre, a commercially competitive cost per computation, or a full multi-satellite training cluster. Google has said that further tests will examine TPU performance under radiation and thermal stress and the operation of its cooling system.

Sources: [Google's Project Suncatcher announcement](https://blog.google/innovation-and-ai/technology/research/google-project-suncatcher/) · [Prototype satellite in orbit](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-prototype/) · [First AI response from the prototype](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/) · [Project Suncatcher technical overview](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/).

## SpaceX: proposed orbital data-centre constellation

SpaceX has described orbital data centres as a potential use of its launch and satellite infrastructure. The proposal is much larger in ambition than Google's early technology demonstrator.

According to the U.S. Federal Communications Commission (FCC), SpaceX filed an application on **30 January 2026** for a non-geostationary satellite system of up to **one million satellites**. The FCC's Space Bureau accepted the application for filing and sought public comment on **4 February 2026**. The notice describes proposed orbital altitudes from **500 to 2,000 kilometres**, multiple orbital inclinations and high-bandwidth optical inter-satellite links, including potential links to Starlink systems.

The legal status matters: accepting an application for filing and seeking comment is not the same as granting authorisation or confirming that the constellation will be built. The one-million-satellite figure is a proposed maximum in the filing, not an existing fleet or a guaranteed deployment target. SpaceX's public statements present the project as a way to combine solar power, large-scale launch capability and networked orbital computing. Those are company plans and projections, not independently demonstrated economics.

Sources: [FCC public notice DA 26-113](https://docs.fcc.gov/public/attachments/DA-26-113A1.pdf) · [SpaceX's orbital data-centre update](https://www.spacex.com/updates/starship-2025).

## Why put computing hardware in space?

Potential advantages include:

- **Solar access:** some orbits receive sunlight for most of each orbit or year, reducing dependence on terrestrial grids and large battery systems.
- **Less local land and water use:** orbital systems would not require the same land footprint or evaporative cooling water as many ground data centres. They still require manufacturing, launch infrastructure and ground stations.
- **Processing near space-based sensors:** satellites can filter, compress or analyse their own observations before transmitting data to Earth.
- **Distributed capacity:** a constellation can add compute in increments and route workloads around failed or unavailable nodes.
- **Potentially scalable deployment:** reusable launch vehicles could lower transport costs if they achieve high flight rates, high payload mass and reliable reuse. This remains a key assumption, not a settled cost advantage.

## The major barriers to success

### 1. Heat rejection is harder than it sounds

Space is cold, but a vacuum is not a giant air conditioner. On Earth, fans and cooling towers move heat into air or water. In orbit, heat must be conducted from processors to radiator surfaces and then emitted as infrared radiation. High-power chips need large radiator areas, suitable surface temperatures and reliable thermal paths. Radiators add mass, area, structural complexity and attitude constraints. Sunlight, Earth albedo and infrared radiation from Earth can also heat the spacecraft.

This is one of the central engineering questions for large orbital data centres. Google is testing heat pipes and radiators; the U.S. Government Accountability Office (GAO) notes that cooling at data-centre scale remains unproven.

### 2. Radiation and hardware reliability

Outside much of Earth's atmospheric protection, energetic particles can cause bit flips, latch-up, component degradation and permanent failures. Shielding adds mass. Radiation-hardened components can cost more or offer lower performance than leading-edge commercial accelerators. Fault-tolerant software, error correction, redundancy and workload migration can reduce the impact, but they do not make failures disappear.

A terrestrial server can be replaced by a technician. A failed orbital accelerator may require an entire satellite to be replaced or serviced by a specialised spacecraft. Frequent replacement could erase the expected economic advantage and create more debris and re-entry activity.

### 3. Launch cost, mass and manufacturing scale

A data centre needs more than processors: it needs solar arrays, radiators, structure, power electronics, batteries, antennas or laser terminals, shielding and propulsion. Every kilogram must be manufactured, tested, transported and deployed. A million-satellite architecture would require a dramatic increase in launch cadence and satellite production, plus supply chains for chips and other components. Reusable heavy-lift launch vehicles could change the economics, but promised payload rates and costs must be demonstrated in sustained operations.

### 4. Networking, latency and data movement

AI training and large distributed workloads move enormous volumes of data between processors. Optical inter-satellite links can offer high throughput, but terminals must maintain precise pointing between fast-moving spacecraft. Clouds, ground-station visibility, routing, link interruptions and handovers complicate continuous service. Data still has to get to and from users on Earth; space does not remove the speed-of-light delay or the need for ground infrastructure.

Low Earth orbit can provide relatively low latency compared with distant orbits, but it does not automatically beat fibre networks for terrestrial users. For many workloads, the cost and time of moving datasets to orbit may outweigh the benefit of solar access.

### 5. Orbital debris and collision management

Large constellations increase the number of objects sharing already busy orbital regions. Operators must coordinate tracking, manoeuvres, conjunction warnings, failed satellites and end-of-life disposal. A malfunctioning satellite that cannot manoeuvre is a collision risk. Collisions can create fragments that threaten other spacecraft, potentially producing a cascading debris problem. A credible plan needs reliable propulsion, tracking, autonomous avoidance, deorbit capability and enforceable disposal rules.

### 6. Maintenance and technology refresh

AI accelerators evolve quickly. A space platform designed around one generation of chips may become economically outdated while still functioning. Upgrading hardware is much harder in orbit than replacing a server rack on Earth. Modular servicing, robotic repair, refuelling and orbital assembly could help, but these capabilities add cost and are not yet routine at data-centre scale.

### 7. Economics and lifecycle footprint

The right comparison is not simply sunlight in space versus electricity on Earth. It is total cost per useful computation over the full system life, including launch, spacecraft manufacture, replacement, networking, insurance, ground stations, regulation, disposal and financing. Terrestrial data centres benefit from mature supply chains, technicians, grid connections and easy upgrades. Orbital systems must outperform them on a workload-by-workload basis.

Space hardware also has an embodied environmental footprint from manufacturing and launches. A system may reduce water use at the point of operation while still creating substantial upstream emissions, materials demand and orbital pollution. The net benefit needs lifecycle analysis rather than assumption.

### 8. Regulation, spectrum and astronomy

Operators need permissions for satellite deployment, radio-frequency use and optical/radio ground links, and they must coordinate with other operators and national regulators. A very large constellation also raises concerns about interference with radio astronomy, optical observations, satellite visibility and the long-term use of orbital space. International coordination becomes increasingly important as the number of spacecraft grows.

## What is the realistic path?

A plausible development sequence is:

1. Demonstrate individual processors operating reliably in orbit.
2. Measure radiation effects, thermal performance, power use and degradation over meaningful periods.
3. Demonstrate high-bandwidth links and coordinated computing across a small number of satellites.
4. Operate a small cluster long enough to establish availability, maintenance needs and real cost per workload.
5. Expand only if launch, manufacturing, networking, cooling and replacement economics work at larger scales.

The most promising early applications may be specialised: processing satellite imagery, scientific observations or other data already generated in space. Large-scale AI training and general-purpose cloud computing are more demanding because they need continuous high-bandwidth links, predictable availability and frequent hardware refreshes.

## Connection to a Dyson swarm

Orbital data centres use solar arrays to power computing platforms, so they resemble one component of the Dyson-swarm idea: many independent structures harvesting energy in space. The difference in scale and location is enormous. A Dyson swarm would orbit a star and aim to intercept a significant fraction of its energy. Today's data-centre proposals orbit Earth and collect only the sunlight falling on their comparatively small solar arrays. They are not Dyson swarms, but they provide a real-world testbed for some of the technologies—autonomous spacecraft, distributed power collection, optical links and thermal radiators—that a far-future swarm might also need.

## Sources and further reading

- U.S. Government Accountability Office, [Science & Tech Spotlight: Data Centers in Space](https://www.gao.gov/products/gao-26-109012) (28 April 2026). A useful independent overview of maturity, opportunities and barriers.
- Federal Communications Commission, [DA 26-113: Space Bureau accepts for filing SpaceX's application for orbital data centers](https://docs.fcc.gov/public/attachments/DA-26-113A1.pdf) (4 February 2026).
- Google Research, [Exploring a space-based, scalable AI infrastructure system design](https://research.google/blog/exploring-a-space-based-scalable-ai-infrastructure-system-design/) (4 November 2025).
- Google, [Behind Project Suncatcher](https://blog.google/innovation-and-ai/models-and-research/google-research/google-project-suncatcher-facts/) (24 September 2026).
- Google, [Project Suncatcher prototype satellite is in orbit](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-prototype/) (1 October 2026).
- Google, [First response from the Project Suncatcher prototype satellite](https://blog.google/innovation-and-ai/models-and-research/google-research/project-suncatcher-satellite-response/) (30 October 2026).
- SpaceX, [Starship and orbital data centres](https://www.spacex.com/updates/starship-2025).
