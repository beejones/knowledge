---
tags:
  - harmonic-drive
  - robotics
  - mechanical-engineering
  - gears
---

A **harmonic drive** (also called a *strain wave gear*) is a highly precise gearbox used in robots, particularly robotic arms and humanoid robots.

Its main purpose is to **reduce motor speed while dramatically increasing torque**, with extremely high positioning accuracy and very little mechanical backlash.

It is one of the key technologies that makes precise robotic movement possible.

## 1. How does a harmonic drive work?



A harmonic drive consists of three main components:

| Component | Function |
|---|---|
| Wave Generator | An elliptical rotating component, usually containing a bearing. |
| Flexspline | A flexible, thin-walled metal cup with external teeth. |
| Circular Spline | A rigid outer ring with internal teeth. |

Here's how it works:

1. The electric motor rotates the Wave Generator.
2. The elliptical shape deforms the flexible Flexspline.
3. The Flexspline engages with the Circular Spline at two opposite locations.
4. As the Wave Generator rotates, these engagement points move around the gearbox.
5. Because the two gears have slightly different numbers of teeth, the Flexspline rotates very slowly in the opposite direction.

The result is a large gear reduction in a very compact package.

## 2. Why is it special?

Consider a typical harmonic drive with a 100:1 reduction ratio.

If the motor rotates 100 times, the output shaft rotates only once.

This provides several advantages:

| Property | Benefit |
|---|---|
| High reduction ratio | Large torque multiplication |
| Near-zero backlash | Extremely precise positioning |
| Compact size | Fits inside robot joints |
| Low weight | Important for humanoid robots |
| High positioning accuracy | Smooth, controlled movement |

One particularly important characteristic is its extremely low backlash.

Backlash is the small amount of mechanical movement that can occur when reversing the direction of a gearbox.

In a conventional gearbox, the teeth have some clearance. This creates a small amount of unwanted movement.

Harmonic drives minimise this problem.

## 3. Why are harmonic drives important in humanoid robots?



Humanoid robots need to control dozens of joints:

- Shoulders
- Elbows
- Wrists
- Hips
- Knees
- Ankles
- Fingers

Each joint needs to generate sufficient torque while remaining compact and lightweight.

For example, consider a humanoid robot lifting a heavy object:

1. The electric motor spins relatively quickly.
2. The harmonic drive reduces the rotational speed.
3. The output torque increases.
4. The robot can precisely control the position of its arm.

This is particularly important for delicate manipulation, where even small positioning errors matter.

## 4. Are there disadvantages?

Yes. Harmonic drives aren't perfect.

- **Friction:** More friction than some conventional gearboxes.
- **Efficiency:** Typically less efficient than planetary gearboxes.
- **Wear:** The flexible component experiences repeated deformation, which can eventually cause fatigue.
- **Shock sensitivity:** Sudden impacts can damage the teeth or flexible component.
- **Cost:** Precision manufacturing makes them relatively expensive.

## 5. Harmonic drive vs. planetary gearbox

An interesting comparison:

| Characteristic | Harmonic Drive | Planetary Gearbox |
|---|---|---|
| Backlash | Extremely low | Low to moderate |
| Torque density | High | High |
| Efficiency | Generally lower | Generally higher |
| Size | Very compact | Compact |
| Durability under shocks | More sensitive | Generally better |
| Precision | Excellent | Good to excellent |
| Cost | Higher | Generally lower |

## 6. Who manufactures them?

One of the best-known manufacturers is Japanese company Harmonic Drive Systems.

Other companies, particularly in China, are developing competing technologies for the rapidly growing humanoid robotics market.

---

### An interesting connection to AI and humanoid robots

There is an important distinction between the intelligence of a humanoid robot and its physical capabilities.

An AI model might understand that it needs to pick up a glass of water. But executing that action requires:

- Sensors to understand the environment.
- AI to determine the movement.
- Motor controllers to translate intentions into commands.
- Gearboxes and actuators to physically execute those commands.

**The harmonic drive is part of the mechanical infrastructure that translates digital intelligence into precise physical movement.**

This is why advances in actuators, motors, gearboxes and batteries are just as important to humanoid robotics as advances in AI models.