#!/usr/bin/env python3
"""Seed Magnetic Pulse Futures articles — original 2-3 year projections."""

from db import get_db

FUTURES = [
    {
        "slug": "altermagnetism-from-lab-to-device-2026-2029",
        "title": "Altermagnetism: From Confirmed Physics to First Devices",
        "subtitle": "The third magnetic phase was experimentally confirmed in 2023-2025. The next three years will determine whether it transforms computing, sensing, and materials science — or remains a laboratory curiosity.",
        "read_time_min": 8,
        "is_featured": 1,
        "tags": "altermagnetism,spintronics,CrSb,MnTe,quantum materials,MRAM",
        "body": """The experimental confirmation of altermagnetism in CrSb and MnTe between 2023 and 2025 was a milestone in condensed matter physics — but Science naming it a "breakthrough of the year" is the kind of recognition that also starts a clock. The question now isn't whether altermagnetism is real. It is. The question is what comes next, and how fast.

## What Has Actually Been Proven

Before projecting forward, it helps to be precise about what the science has established. Two materials — chromium antimony (CrSb) and manganese telluride (MnTe) — have been confirmed as altermagnets through ARPES measurements. CrSb holds the record with roughly 1 electron-volt of spin splitting near the Fermi level. MnTe sits around 0.8 eV.

Both materials share the defining property: zero net magnetization in real space, combined with large, symmetry-broken spin splitting in momentum space. The electrons in these materials see spin-polarized bands without the material carrying any macroscopic magnetic moment.

This combination is theoretically significant for several reasons. Spin-polarized currents without stray fields, eV-scale splitting without spin-orbit coupling, and anomalous Hall effects that can be controlled by magnetic order orientation — these are capabilities that neither ferromagnets nor conventional antiferromagnets offer simultaneously.

The RuO₂ controversy remains a note of caution. Early enthusiasm for ruthenium dioxide as an altermagnetic candidate has been substantially dampened by neutron and muon studies suggesting its bulk may be nonmagnetic. Claims derived from early RuO₂ literature should be treated carefully. CrSb and MnTe are independently confirmed.

## The Two-Year Materials Problem

The immediate constraint on altermagnetic devices is the materials library. Two confirmed bulk altermagnets is not a device portfolio. The field needs thin-film deposition, interface engineering, and stability at operating temperatures — none of which have been demonstrated at the level required for integration.

The work happening right now in major research groups in Germany, Japan, the United States, and China is focused on expanding the confirmed materials list and characterizing thin-film behavior. AI-accelerated crystal structure prediction — the same tools that identified hundreds of candidate altermagnets from symmetry analysis — is generating a pipeline of candidates. The experimental backlog is long.

By 2027, the realistic expectation is a confirmed library of 8-15 altermagnetic materials with characterized thin-film properties, at least 2-3 showing stability under device-relevant conditions (substrate compatibility, temperature cycling, interface quality). That is a necessary precondition for device demonstrations.

## The Device Timeline

The first application domain for altermagnetism is almost certainly magnetic memory. The combination of fast switching (antiferromagnetic dynamics operate at terahertz frequencies, orders of magnitude faster than ferromagnetic gigahertz switching) with spin-polarized readout (the spin-split bands enable electrical detection of the magnetic state) directly addresses the primary limitation of antiferromagnetic memory: it switches fast but you can't easily read the state.

Altermagnets retain the switching speed while solving the readout problem. The anomalous Hall effect provides an electrical signal that changes with Néel vector orientation — meaning you can read the magnetic state through a voltage measurement without applying a disruptive external field.

A first-generation altermagnetic memory cell demonstration in a research setting is plausible by 2027. A prototype integrated memory element — not a product, but a demonstrated functioning cell with read and write operations — could appear by 2028.

Full industrial development timelines for semiconductor integration are measured in decades, not years. The honest 2029 projection is: confirmed device demonstrations in research settings, foundry interest in altermagnetic materials, and the first dedicated research programs at major chip companies. Not consumer products.

## The Sensing Opportunity

An underappreciated near-term application is magnetic sensing. The magneto-optical Kerr effect in altermagnets — experimentally confirmed in late 2024 — enables optical detection of magnetic state changes with sensitivity that could exceed current Hall-effect sensors.

The market for precision magnetic sensors in automotive (position sensing, current sensing), medical (MEG, MRI gradient monitoring), and industrial (non-destructive testing) is substantial. A sensing application has a lower integration bar than memory: you need a working device, not CMOS process compatibility.

By 2028, expect the first altermagnetic sensor demonstrations targeting specific market applications. These will be research-grade instruments initially, but the path from research instrument to commercial sensor is considerably shorter than the path to memory chip.

## What the Next Three Years Actually Determine

The period from 2026 to 2029 will establish whether altermagnetism is a genuine platform technology or an interesting physical phenomenon with limited practical reach. Three questions will determine the answer:

**Materials breadth**: Does the confirmed library expand to include room-temperature-stable thin-film materials compatible with existing semiconductor substrates? If yes, device integration becomes tractable. If the only confirmed altermagnets require cryogenic conditions or exotic substrates, the applications timeline extends by a decade.

**Interface physics**: Altermagnetic spintronic devices require spin-polarized currents to cross material interfaces. Understanding and controlling interface spin transport in altermagnetic heterostructures is a research frontier that is just opening. Progress here determines everything downstream.

**Competing technology**: MRAM based on conventional ferromagnetic materials is already in production. STT-MRAM from Everspin ships today. SOT-MRAM prototypes exist at TSMC and Samsung. Altermagnetic memory needs to offer advantages compelling enough to justify the development cost of working with new materials. Speed and energy efficiency are the arguments. They need to be demonstrated, not just projected.

The physics is real. The opportunity is genuine. The timeline is measured in years, not months.""",
    },
    {
        "slug": "mram-spintronics-reshaping-computing-memory",
        "title": "The MRAM Decade: How Spintronics Reshapes the Memory Hierarchy",
        "subtitle": "Spin-transfer torque MRAM is already in production. Spin-orbit torque MRAM prototypes are running at TSMC and Samsung. The next three years close the density gap that has kept magnetic memory out of the data center.",
        "read_time_min": 7,
        "tags": "MRAM,spintronics,STT-MRAM,SOT-MRAM,memory,semiconductors,TSMC",
        "body": """Magnetic random-access memory has been five years away from mainstream adoption for approximately twenty years. That description is no longer fair. STT-MRAM from Everspin Technologies ships today in industrial and automotive applications. TSMC's embedded MRAM process is in production for microcontroller and IoT applications. Samsung's foundry offers MRAM options. The technology is real, it's shipping, and the engineering trajectory over the next three years is clear enough to project with reasonable confidence.

## Where MRAM Stands Today

The current generation of STT-MRAM (spin-transfer torque) occupies a specific performance niche: non-volatile memory with SRAM-like speed, significantly slower write endurance than SRAM but far better than NAND flash, and data retention without power. The sweet spot is embedded applications — microcontrollers, automotive ECUs, wearable devices, IoT endpoints — where eliminating battery-backed SRAM or dealing with flash's write cycle limitations creates a real problem.

Everspin's discrete STT-MRAM products at 1Gb density are competitive with specialty SRAM in latency-sensitive industrial applications. TSMC's 22nm embedded MRAM process has enabled a new class of ultra-low-power microcontrollers from STMicroelectronics, NXP, and others. This is not a niche curiosity: tens of millions of MRAM-equipped devices shipped in 2025.

The limitation that has kept MRAM out of data center DRAM replacement is density. Magnetic tunnel junctions — the core memory cell — require three-dimensional magnetic structure that doesn't scale as efficiently as capacitor-based DRAM cells. Today's MRAM sits at 1-4 Gb per chip while DRAM ships at 32-64 Gb. Closing that gap is the central engineering challenge of the next decade.

## SOT-MRAM: The Next Generation

Spin-orbit torque MRAM addresses the fundamental write-speed and endurance limitation of STT-MRAM. In STT designs, the read and write current paths share the same tunnel junction, creating a reliability conflict: the write current that switches the magnetic state also stresses the tunnel barrier that enables reading. Over millions of cycles, this degrades cell endurance.

SOT-MRAM separates read and write paths. A heavy-metal underlayer (typically tungsten, platinum, or tantalum) drives switching through spin-orbit coupling, while the tunnel junction handles only the read operation. The result: write speeds that approach 1 nanosecond (STT writes in the 2-10 nanosecond range), significantly improved endurance, and lower write energy.

TSMC has SOT-MRAM processes in development. Samsung's advanced memory division has demonstrated SOT-MRAM cells. The materials challenge — finding heavy metals with sufficient spin Hall conductivity while maintaining CMOS process compatibility — is largely solved at the research level. The engineering work now is yield, uniformity, and integration.

By 2027, production-capable SOT-MRAM processes are the realistic projection at leading-edge foundries. Not high-volume production of standalone memory chips, but embedded SOT-MRAM available as a process option for advanced system-on-chip designs.

## The Density Scaling Path

The density gap between MRAM and DRAM is closing through two parallel approaches.

The first is vertical stacking. 3D MRAM — analogous to 3D NAND flash — stacks multiple layers of magnetic tunnel junctions. IBM Research and several academic groups have demonstrated vertical MRAM arrays. The engineering is harder than 3D NAND (magnetic materials don't like the same thermal budgets as silicon oxide), but it's a tractable problem. Expect the first 3D MRAM demonstrations from major foundries by 2027-2028.

The second is aggressive cell scaling. The minimum feature size for reliable magnetic tunnel junction switching has been declining with improved deposition equipment and cell geometry optimization. Moving from today's 20-40nm cells toward 10-15nm cells would roughly double areal density without architectural changes. This requires improved deposition uniformity and new materials for the reference layer, both active areas of development.

By 2029, the realistic projection is MRAM reaching 16-32 Gb per chip in specialized high-performance variants, and embedded MRAM available at 10nm class nodes. DRAM replacement remains a 2030s story, but the gap will be visible as closing.

## The Killer Application: Cache and Storage Class Memory

The application that justifies MRAM's cost premium relative to DRAM is storage-class memory — the tier between DRAM and NAND flash that Intel's Optane products (now discontinued) tried to establish with phase-change memory.

MRAM is technically better suited to SCM than Optane was: faster writes, better endurance, no need for expensive memory controllers to manage write wear. The challenge is manufacturing cost, not performance.

As MRAM density improves and process costs fall with volume, the SCM opportunity becomes realistic. By 2028, expect the first MRAM-based storage class memory products targeting AI inference acceleration — a workload where random-access latency to model weights determines throughput, and where MRAM's combination of DRAM speed and non-volatility has direct value.

## What This Means for the Data Center

The data center MRAM story over the next three years isn't about replacing DRAM. It's about AI inference infrastructure, where non-volatile memory that retains model weights through power cycles, combined with low-latency random access, could eliminate the startup overhead of reloading large models from storage.

Systems that currently boot a large language model into DRAM from NVMe storage over 30-90 seconds could instead power on with weights pre-loaded in non-volatile MRAM, ready in milliseconds. At scale — thousands of inference servers — this represents meaningful operational efficiency.

The companies positioned for this window are Everspin (the only standalone MRAM manufacturer), TSMC (embedded MRAM process leadership), and the handful of fabless design companies building AI inference chips on advanced nodes with embedded memory requirements.""",
    },
    {
        "slug": "permanent-magnet-independence-2026-2029",
        "title": "The Permanent Magnet Independence Race",
        "subtitle": "China controls over 85% of rare earth processing. Neodymium-iron-boron magnets are inside every EV motor, wind turbine, and defense system. The next three years are the critical window for Western supply chain alternatives.",
        "read_time_min": 7,
        "tags": "permanent magnets,rare earth,neodymium,NdFeB,supply chain,critical minerals,EV",
        "body": """The permanent magnet inside an electric vehicle motor is roughly 2 kilograms of neodymium-iron-boron alloy. A single offshore wind turbine generator contains between 600 kilograms and 2 metric tons. An F-35 fighter jet requires approximately 900 pounds of rare earth materials. The global supply chain for these materials runs through China at every significant processing stage, and the geopolitical implications of that dependence are now driving capital allocation at the governmental level across the United States, Europe, Japan, South Korea, and Australia.

The question for 2026-2029 is not whether this situation changes. It is changing. The question is how fast, where the new capacity lands, and whether the alternative materials and processing technologies under development reach commercial scale in time to matter.

## The NdFeB Supply Chain Problem

Neodymium-iron-boron magnets were invented simultaneously by General Motors and Sumitomo Special Metals in 1982. They remain the dominant high-performance permanent magnet material, and their dominance reflects genuine physics: NdFeB has the highest energy density (measured as BHmax) of any practical permanent magnet material, enabling smaller, lighter motors for the same power output.

China's position in NdFeB is structural. It controls roughly 70% of rare earth mining (by value), over 85% of rare earth separation and processing capacity, and approximately 90% of NdFeB magnet manufacturing. Export restrictions on rare earth metals — announced by China in 2023 and expanded through 2025 — have not yet caused supply catastrophe for Western manufacturers, but they have compressed margins, increased inventory carrying costs, and forced procurement teams to compete for spot market material at elevated prices.

The Defense Production Act investments in the United States, EU Critical Raw Materials Act provisions, and Japanese rare earth diversification programs are all responses to the same underlying vulnerability.

## What's Actually Being Built: 2024-2026 Investments

The investment activity in rare earth processing and NdFeB magnet manufacturing outside China over 2024-2026 has been substantial by historical standards.

MP Materials in Mountain Pass, California, completed its Phase 2 expansion in 2025, adding rare earth separation and metal production capacity that reduces US dependence on Chinese processing for domestic mining output. Its magnet manufacturing facility in Fort Worth, Texas, is targeting production of sintered NdFeB magnets for defense and EV customers by 2026-2027.

Lynas Rare Earths in Western Australia — the largest non-Chinese rare earth producer — expanded its Malaysian processing facility and began construction of a heavy rare earth processing facility in Western Australia, targeting operational status in 2027.

Vacuumschmelze (VAC) in Germany, now under US private equity ownership following national security review, is the only significant European producer of sintered NdFeB magnets, and has been targeted for capacity expansion under EU strategic minerals funding.

Niron Magnetics in Minneapolis — a spin-out from University of Minnesota research — has demonstrated iron nitride magnets (Fe₁₆N₂) in commercial quantities. Iron nitride contains no rare earth elements and achieves energy density competitive with mid-grade NdFeB. Commercial production remains unproven at scale, but the materials science is validated.

## Alternative Magnet Materials: The 2026-2029 Development Window

Three alternative magnet material classes are in development, each with different timelines and performance profiles.

**Iron nitride (Fe₁₆N₂)** is the closest to commercial readiness. Niron Magnetics and academic groups in Japan have demonstrated films with properties approaching NdFeB, and Niron's continuous casting process has achieved bulk production at laboratory scale. The challenge is manufacturing uniformity — iron nitride is thermodynamically metastable, meaning the manufacturing process must prevent the material from reverting to more stable but magnetically weaker iron phases. Niron targets commercial product availability by 2027. If they succeed, this is the most disruptive development in permanent magnets since NdFeB itself.

**Mn-Bi and Mn-Al magnets** are rare-earth-free alternatives with lower energy density than NdFeB but no supply chain dependence. They are best suited for moderate-performance applications — industrial motors, consumer appliances, some automotive applications — rather than high-performance EV traction motors or wind turbines. Several companies in South Korea and the United States are commercializing Mn-Bi variants, targeting 2026-2028 production.

**Modified NdFeB with reduced heavy rare earth content** is the near-term pragmatic approach. Heavy rare earths (dysprosium, terbium) added to NdFeB prevent coercivity degradation at elevated temperatures — essential for EV motors that get hot. Reducing heavy rare earth content while maintaining high-temperature performance through grain boundary engineering and alloy composition optimization is an active engineering effort. This doesn't eliminate rare earth dependence, but reduces the fraction requiring Chinese processing.

## The 2029 Landscape

By 2029, the realistic projection is a meaningfully more diversified rare earth and magnet supply chain, but not an independent one. MP Materials and Lynas will have demonstrated US and Australian processing capacity that covers a portion of defense and critical application needs. Iron nitride magnets, if Niron's manufacturing scale-up succeeds, will have found a commercial foothold in specific applications. NdFeB magnet manufacturing will have expanded significantly outside China, though Chinese processing of rare earth feedstock will remain dominant.

The supply chain will be more resilient, not independent. Full independence — from mining through processing through finished magnets — requires either solving the iron nitride manufacturing problem at scale or accepting that some applications will use lower-performing rare-earth-free magnets while high-performance applications remain partially Chinese-dependent.

The policy window is now. The investments being made in 2026-2028 will determine the supply chain structure for the 2030s.""",
    },
    {
        "slug": "magnetic-medicine-therapeutic-fields-violet-ray-revival",
        "title": "Magnetic Medicine: High-Frequency Fields, Therapeutic Applications, and the Science of Electromagnetic Healing",
        "subtitle": "From MRI advances to pulsed electromagnetic field therapy, from transcranial magnetic stimulation to modern violet ray devices — the therapeutic application of magnetic and high-frequency electrical fields is undergoing a rigorous scientific renaissance.",
        "read_time_min": 9,
        "tags": "magnetic therapy,PEMF,TMS,MRI,violet ray,high frequency,therapeutic magnetics",
        "body": """The idea that magnetic and electrical fields can influence biological tissue is not new. What is new is the quality of the evidence, the precision of the delivery systems, and the expanding range of conditions being investigated through properly designed clinical trials. The field of therapeutic electromagnetics is sorting itself — separating the well-evidenced from the speculative, and building a scientific foundation that is considerably more rigorous than the claims made for early electrical devices in the 19th and early 20th centuries.

Understanding where this field is going requires understanding both what is established and what remains frontier science.

## What Is Established: FDA-Approved Electromagnetic Therapies

The most rigorously validated electromagnetic therapies are those that have navigated FDA approval, and the list is larger than most people realize.

**Transcranial Magnetic Stimulation (TMS)** is FDA-approved for treatment-resistant major depression, obsessive-compulsive disorder, and smoking cessation. TMS uses a coil positioned near the scalp to generate rapidly changing magnetic fields that induce electrical currents in specific cortical regions. The mechanism is well-understood: changing magnetic fields induce currents in conductive tissue (Faraday's law), and those induced currents depolarize neurons. Clinical trial evidence for TMS in depression is substantial — multiple large randomized controlled trials show response rates of 50-60% in patients who have failed at least two antidepressant medications.

The current generation of TMS devices delivers focused magnetic pulses to cortical surface areas of approximately 1-2 cm². Next-generation deep TMS (dTMS) — using H-coil configurations developed at the Weizmann Institute — penetrates to subcortical structures. Brainsway's dTMS is FDA-approved for depression and OCD, and clinical trials for Alzheimer's disease, PTSD, and autism spectrum disorder are ongoing.

By 2027, expect expanded FDA approvals for TMS in PTSD (trials are in Phase III) and potentially Alzheimer's disease (early evidence is promising but trials are still enrolling).

**Pulsed Electromagnetic Field Therapy (PEMF)** has FDA clearance for specific orthopedic applications: bone growth stimulation for nonunion fractures and spinal fusion. The Orthofix bone growth stimulator and similar devices are reimbursed by Medicare and covered by most insurers for appropriate indications. The mechanism involves inducing weak electrical currents in bone tissue that stimulate osteoblast activity and bone formation. The clinical evidence for fracture nonunion is sufficiently strong that orthopedic PEMF is standard of care in appropriate cases.

The broader PEMF literature — covering pain, inflammation, wound healing, cartilage repair — is larger and more varied in quality. Some of it is compelling, some of it is underpowered or poorly controlled. The trajectory is toward better-designed trials and more rigorous characterization of field parameters (frequency, intensity, waveform, duration) that determine efficacy.

**Magnetic Resonance Imaging (MRI)** is the most widely deployed therapeutic-adjacent magnetic technology, and the engineering roadmap over the next three years is clear. 7-Tesla whole-body MRI systems are transitioning from research-only to clinical use following FDA approval of the Siemens Magnetom Terra for clinical brain and MSK imaging. 10.5-Tesla research systems at the University of Minnesota are producing images of detail previously impossible. Ultra-low-field MRI systems from Hyperfine, using permanent magnets rather than superconducting coils, are opening MRI access in settings where traditional high-field systems are impossible — emergency departments, ICUs, point-of-care settings in developing countries.

## High-Frequency Electrical Fields: The Violet Ray Lineage

The violet ray device — a high-voltage, high-frequency, low-current electrical apparatus using a Tesla coil to ionize gas in a glass electrode — was a mainstream medical device in the early 20th century. It was used by physicians, advertised in medical journals, and sold through respectable channels before the FDA's predecessor agencies began restricting unsupported medical claims in the 1940s and 1950s.

The devices were not pure quackery. High-frequency electrical fields do have measurable biological effects: germicidal action through ozone generation, mild circulatory stimulation, and surface drying effects. What was largely absent was the kind of controlled clinical investigation that would characterize which effects, at what parameters, in which conditions, produced genuine therapeutic benefit versus placebo.

Modern high-frequency electrical devices in dermatology are a direct descendant of this lineage. High-frequency facial devices — using the same fundamental Tesla coil principle — are sold today for professional esthetic use. The germicidal effects are genuine: ozone produced by high-frequency electrical discharge in air kills surface bacteria, which is useful in acne treatment. The mechanism is real; the application is narrower than the broad claims made in 1910.

What the next three years will clarify is whether modern research into electromagnetic effects on skin repair, wound healing, and microbial control produces findings rigorous enough to support cleared medical devices in specific indications. Several groups are investigating radiofrequency-stimulated collagen remodeling, high-frequency ozone generation for wound care, and electromagnetic acceleration of epithelial repair. The science is more careful than a century ago. The question is whether the effects are clinically meaningful at safe exposure levels.

## The Frontier: Electromagnetic Oncology and Neurodegeneration

The most ambitious applications of electromagnetic therapeutics being investigated today are in cancer and neurodegeneration.

**Tumor-treating fields (TTFields)** — delivered by Novocure's Optune device — use low-intensity, intermediate-frequency alternating electric fields to interfere with cell division in rapidly dividing tumor cells. The device is FDA-approved as adjunctive therapy for glioblastoma multiforme, and trials in lung cancer, ovarian cancer, and pancreatic cancer are ongoing. The mechanism involves disruption of mitotic spindle formation through dielectrophoretic effects. This is not magnetic therapy — it's electrical — but it sits in the same landscape of electromagnetic biological interaction and represents one of the few genuinely novel oncology mechanisms to achieve clinical validation in recent years.

By 2027-2028, TTFields trial results in lung and pancreatic cancer will be reported. If positive, this could meaningfully expand the market and legitimize the broader category of electromagnetic oncology intervention.

**Transcranial ultrasound and magnetic stimulation for Alzheimer's** is being investigated by multiple groups. The hypothesis is that precisely targeted electromagnetic stimulation of hippocampal and entorhinal circuits, combined with gamma-frequency entrainment (40Hz), can reduce amyloid burden and slow cognitive decline. The MIT group led by Li-Huei Tsai has demonstrated gamma entrainment effects in mouse models and small human trials. Larger trials with cognitive endpoints are now running.

## The Honest Projection

By 2029, the landscape of therapeutic electromagnetics will include: expanded TMS approvals in psychiatry and neurology, routine clinical PEMF for orthopedic indications with expanding insurance coverage, 7T MRI as a clinical standard at major medical centers, point-of-care low-field MRI in emergency settings, and potentially expanded TTFields indications in oncology.

The frontier applications — electromagnetic Alzheimer's treatment, high-frequency wound care devices, and the various PEMF applications in pain and inflammation — will have better evidence, more FDA clearances in specific indications, and clearer separation of what works from what doesn't.

The violet ray tradition — the idea that high-frequency electrical fields have therapeutic potential — is not going away. It's being subjected to the scientific scrutiny it never received the first time around. Some of what it claimed will be validated. Most of the specific claims from 1910 will not. The underlying physics is real; the therapeutic applications are narrower and more specific than historical marketing suggested.

What the next three years produce is clarity.""",
    },
]


def seed_futures():
    conn = get_db()
    count = 0
    for article in FUTURES:
        try:
            conn.execute(
                """INSERT OR IGNORE INTO futures
                   (slug, title, subtitle, author, read_time_min, tags, body, is_featured)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (article["slug"], article["title"], article.get("subtitle",""),
                 article.get("author", "Magnetic Pulse Editorial"),
                 article.get("read_time_min", 7), article.get("tags",""),
                 article.get("body",""), article.get("is_featured", 0))
            )
            if conn.execute("SELECT changes()").fetchone()[0]:
                count += 1
        except Exception as e:
            print(f"Futures seed error: {e}")
    conn.commit()
    conn.close()
    print(f"Futures: {count} articles seeded")


if __name__ == "__main__":
    seed_futures()
