"""
Generate comprehensive Industrial Knowledge PDFs for RAG testing.
Topics: Industrial IoT, Cybersecurity, AI in Manufacturing, Safety Standards
"""

from fpdf import FPDF
import os

OUTPUT_DIR = "backend/documents"
os.makedirs(OUTPUT_DIR, exist_ok=True)


class IndustrialPDF(FPDF):
    """Custom PDF with consistent formatting."""

    def header(self):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, "Industrial Knowledge AI - Reference Document", align="C")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def add_title(self, title):
        self.set_font("Helvetica", "B", 20)
        self.set_text_color(20, 60, 120)
        self.cell(0, 15, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(5)

    def add_heading(self, text):
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(30, 80, 140)
        self.ln(5)
        self.cell(0, 10, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)

    def add_subheading(self, text):
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(50, 100, 160)
        self.ln(3)
        self.cell(0, 8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def add_body(self, text):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 6, text)
        self.ln(2)


# =============================================
# PDF 1: Industrial IoT and Cybersecurity
# =============================================

def create_iiot_cybersecurity_pdf():
    pdf = IndustrialPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # Page 1
    pdf.add_page()
    pdf.add_title("Industrial IoT & Cybersecurity")

    pdf.add_heading("1. Introduction to Industrial IoT (IIoT)")
    pdf.add_body(
        "The Industrial Internet of Things (IIoT) refers to the extension of IoT technology to industrial "
        "applications such as manufacturing, energy, transportation, and healthcare. IIoT integrates sensors, "
        "instruments, and autonomous devices connected through the internet to collect, exchange, and analyze data. "
        "This technology enables real-time monitoring, predictive maintenance, and process optimization in industrial settings.\n\n"
        "Key characteristics of IIoT include machine-to-machine communication (M2M), big data analytics, "
        "cyber-physical systems, and cloud computing integration. Unlike consumer IoT, IIoT focuses on "
        "mission-critical applications where reliability, safety, and security are paramount.\n\n"
        "The global IIoT market is projected to reach $263.4 billion by 2027, growing at a CAGR of 16.7%. "
        "Major industries adopting IIoT include oil and gas (predictive maintenance), manufacturing (smart factories), "
        "utilities (smart grids), and transportation (fleet management)."
    )

    pdf.add_heading("2. IIoT Architecture and Components")
    pdf.add_subheading("2.1 Edge Layer")
    pdf.add_body(
        "The edge layer consists of physical devices, sensors, and actuators deployed in the industrial environment. "
        "Common sensors include temperature sensors (thermocouples, RTDs), pressure transducers, vibration sensors "
        "(accelerometers), flow meters, and proximity sensors. Edge devices often run real-time operating systems "
        "(RTOS) and communicate using industrial protocols such as Modbus, PROFINET, EtherNet/IP, and OPC-UA.\n\n"
        "Edge computing has become critical in IIoT, allowing data processing closer to the source. This reduces "
        "latency from 100ms (cloud) to under 10ms (edge), which is essential for time-sensitive industrial processes "
        "like robotic welding, CNC machining, and power grid management."
    )

    pdf.add_subheading("2.2 Network Layer")
    pdf.add_body(
        "The network layer provides connectivity between edge devices and cloud platforms. Industrial networks "
        "typically use a combination of wired (Ethernet, fiber optic) and wireless (Wi-Fi 6, 5G, LoRaWAN, Zigbee) "
        "technologies. The choice depends on bandwidth requirements, range, power consumption, and environmental conditions.\n\n"
        "5G networks are transforming IIoT with ultra-reliable low-latency communication (URLLC) offering latency "
        "below 1ms, massive machine-type communications (mMTC) supporting up to 1 million devices per square kilometer, "
        "and enhanced mobile broadband (eMBB) with speeds up to 20 Gbps. Time-Sensitive Networking (TSN) over Ethernet "
        "is another key technology enabling deterministic communication for industrial automation."
    )

    pdf.add_subheading("2.3 Platform Layer")
    pdf.add_body(
        "The platform layer includes cloud and hybrid infrastructure for data storage, processing, and analytics. "
        "Major IIoT platforms include Siemens MindSphere, GE Predix, PTC ThingWorx, Microsoft Azure IoT, and AWS IoT Core. "
        "These platforms provide device management, data ingestion, real-time analytics, machine learning capabilities, "
        "and application development tools.\n\n"
        "Digital twins are a key platform capability, creating virtual representations of physical assets. "
        "A digital twin of a turbine, for example, can simulate performance under different conditions, predict "
        "failures before they occur, and optimize maintenance schedules. GE reports that digital twins have saved "
        "airlines up to $12 million annually per fleet through optimized maintenance."
    )

    # Page 2
    pdf.add_page()
    pdf.add_heading("3. Cybersecurity Threats in Industrial Systems")
    pdf.add_subheading("3.1 Common Attack Vectors")
    pdf.add_body(
        "Industrial control systems (ICS) face unique cybersecurity threats that can have physical consequences. "
        "The most significant attack vectors include:\n\n"
        "Phishing and Social Engineering: Over 90% of successful cyberattacks begin with a phishing email. "
        "In industrial environments, attackers target engineers and operators with spear-phishing campaigns "
        "containing malicious attachments or links that deploy malware on engineering workstations.\n\n"
        "Supply Chain Attacks: Compromising vendors or third-party software to gain access to industrial networks. "
        "The SolarWinds attack (2020) demonstrated how supply chain compromise could affect over 18,000 organizations. "
        "In ICS, compromised firmware updates for PLCs or RTUs can provide persistent backdoor access.\n\n"
        "Remote Access Exploitation: The shift to remote operations during COVID-19 increased the attack surface. "
        "VPN vulnerabilities, exposed RDP ports, and misconfigured remote access gateways are common entry points. "
        "A 2021 study found that 83% of ICS organizations had at least one remote access vulnerability.\n\n"
        "Protocol Exploitation: Many industrial protocols (Modbus, DNP3, BACnet) were designed without security. "
        "They lack authentication, encryption, and integrity checking, making them vulnerable to man-in-the-middle "
        "attacks, replay attacks, and command injection."
    )

    pdf.add_subheading("3.2 Notable Industrial Cyber Attacks")
    pdf.add_body(
        "Stuxnet (2010): The first known cyber weapon targeting industrial systems, Stuxnet was a sophisticated "
        "worm that targeted Siemens Step 7 software used to program PLCs controlling uranium enrichment centrifuges "
        "at Iran's Natanz facility. It caused approximately 1,000 centrifuges to self-destruct by manipulating "
        "rotor speeds while displaying normal readings to operators.\n\n"
        "Ukraine Power Grid Attack (2015): Russian-linked hackers used BlackEnergy malware and the KillDisk tool "
        "to compromise three Ukrainian power distribution companies. The attack caused a power outage affecting "
        "approximately 230,000 customers for up to six hours. It was the first confirmed cyberattack to cause "
        "a power grid blackout.\n\n"
        "TRITON/TRISIS (2017): Attackers targeted the Triconex Safety Instrumented System (SIS) at a Saudi Arabian "
        "petrochemical plant. The malware was designed to disable safety systems that prevent catastrophic equipment "
        "failures, explosions, and toxic releases. The attack was detected only because a bug in the malware "
        "triggered a safety shutdown.\n\n"
        "Colonial Pipeline (2021): A ransomware attack by the DarkSide group forced the shutdown of the largest "
        "fuel pipeline in the United States for six days. The attack, which began with a compromised VPN credential, "
        "led to fuel shortages across the southeastern US and a $4.4 million ransom payment.\n\n"
        "Oldsmar Water Treatment Plant (2021): An attacker remotely accessed the SCADA system of a Florida water "
        "treatment facility and attempted to increase sodium hydroxide (lye) levels to potentially dangerous "
        "concentrations (from 100 ppm to 11,100 ppm). An alert operator noticed the change and reversed it immediately."
    )

    # Page 3
    pdf.add_page()
    pdf.add_heading("4. Industrial Cybersecurity Frameworks")
    pdf.add_subheading("4.1 IEC 62443 (ISA/IEC 62443)")
    pdf.add_body(
        "IEC 62443 is the most comprehensive cybersecurity standard for industrial automation and control systems. "
        "It defines four security levels (SL 1-4):\n\n"
        "SL 1: Protection against casual or coincidental violation\n"
        "SL 2: Protection against intentional violation using simple means\n"
        "SL 3: Protection against sophisticated attacks using moderate resources\n"
        "SL 4: Protection against state-sponsored attacks using extensive resources\n\n"
        "The standard covers the entire lifecycle from design through decommissioning and addresses roles for "
        "asset owners, system integrators, and component manufacturers. Key requirements include network segmentation, "
        "access control, data integrity, and security monitoring."
    )

    pdf.add_subheading("4.2 NIST Cybersecurity Framework")
    pdf.add_body(
        "The NIST Cybersecurity Framework provides a risk-based approach organized around five core functions:\n\n"
        "Identify: Asset management, business environment, governance, risk assessment, and supply chain risk management.\n"
        "Protect: Access control, awareness training, data security, information protection, maintenance, and protective technology.\n"
        "Detect: Anomalies and events, security continuous monitoring, and detection processes.\n"
        "Respond: Response planning, communications, analysis, mitigation, and improvements.\n"
        "Recover: Recovery planning, improvements, and communications.\n\n"
        "For industrial environments, NIST SP 800-82 (Guide to ICS Security) provides specific guidance on "
        "securing SCADA systems, DCS, PLCs, and other industrial control components."
    )

    pdf.add_subheading("4.3 Purdue Model and Network Segmentation")
    pdf.add_body(
        "The Purdue Enterprise Reference Architecture defines six levels of network segmentation:\n\n"
        "Level 0 - Process: Physical sensors and actuators\n"
        "Level 1 - Basic Control: PLCs, RTUs, and safety systems\n"
        "Level 2 - Area Supervisory: HMIs, engineering workstations, SCADA servers\n"
        "Level 3 - Site Operations: Historian servers, domain controllers, patch management\n"
        "DMZ - Demilitarized Zone: Jump servers, data diodes, proxy servers\n"
        "Level 4/5 - Enterprise: Business systems, ERP, email, internet access\n\n"
        "The critical principle is that traffic should never flow directly between the enterprise network (Level 4/5) "
        "and the control network (Level 0-2) without passing through the DMZ. Industrial firewalls, data diodes, "
        "and network monitoring systems enforce this separation."
    )

    # Page 4
    pdf.add_page()
    pdf.add_heading("5. Best Practices for IIoT Security")
    pdf.add_body(
        "Implementing robust IIoT security requires a defense-in-depth strategy with multiple layers of protection:\n\n"
        "1. Asset Inventory and Visibility: Maintain a comprehensive inventory of all connected devices, including "
        "firmware versions, communication protocols, and network connections. Tools like Claroty, Nozomi Networks, "
        "and Dragos provide passive network monitoring for OT asset discovery.\n\n"
        "2. Network Segmentation: Implement the Purdue Model with industrial firewalls between zones. Use VLANs, "
        "micro-segmentation, and zero-trust architecture to limit lateral movement. Deploy data diodes for "
        "unidirectional data flow from control networks to business networks.\n\n"
        "3. Patch Management: Establish a structured patching program that balances security with operational "
        "requirements. Test patches in a staging environment before deployment. For legacy systems that cannot "
        "be patched, implement compensating controls like network isolation and application whitelisting.\n\n"
        "4. Access Control: Implement multi-factor authentication (MFA) for all remote access. Use role-based "
        "access control (RBAC) with the principle of least privilege. Disable default credentials on all devices. "
        "Implement jump servers (bastion hosts) for administrative access to control networks.\n\n"
        "5. Monitoring and Detection: Deploy intrusion detection systems (IDS) designed for industrial protocols. "
        "Implement Security Information and Event Management (SIEM) with OT-specific use cases. Monitor for "
        "anomalous network traffic, unauthorized configuration changes, and unusual PLC programming activities.\n\n"
        "6. Incident Response: Develop and regularly test an ICS-specific incident response plan. Include OT "
        "engineers in the response team. Establish manual override procedures for critical processes. Maintain "
        "offline backups of PLC programs, HMI configurations, and network configurations.\n\n"
        "7. Security Awareness Training: Train operators and engineers on cybersecurity risks specific to "
        "industrial environments. Conduct regular phishing simulations. Include cybersecurity in safety culture.\n\n"
        "8. Vendor Risk Management: Assess the cybersecurity posture of third-party vendors and integrators. "
        "Include cybersecurity requirements in procurement specifications. Monitor supply chain integrity."
    )

    pdf.add_heading("6. Emerging Technologies in IIoT Security")
    pdf.add_body(
        "AI-Powered Threat Detection: Machine learning algorithms can establish baselines of normal industrial "
        "network behavior and detect anomalies that may indicate cyber threats. Deep learning models trained on "
        "industrial protocol data can identify sophisticated attacks that evade signature-based detection.\n\n"
        "Blockchain for Supply Chain Security: Distributed ledger technology can provide tamper-proof records of "
        "firmware updates, configuration changes, and component provenance. This helps prevent supply chain attacks "
        "and ensures the integrity of industrial components.\n\n"
        "Zero Trust Architecture for OT: Extending zero-trust principles to industrial networks means continuously "
        "verifying every device and user, regardless of network location. Software-defined perimeters and "
        "micro-segmentation enable granular access control even within the control network.\n\n"
        "Quantum-Safe Cryptography: As quantum computers threaten current encryption, industrial systems must "
        "prepare for post-quantum cryptography. NIST has standardized algorithms like CRYSTALS-Kyber (key exchange) "
        "and CRYSTALS-Dilithium (digital signatures) that are resistant to quantum attacks."
    )

    filepath = os.path.join(OUTPUT_DIR, "Industrial_IoT_Cybersecurity_Guide.pdf")
    pdf.output(filepath)
    print(f"Created: {filepath}")


# =============================================
# PDF 2: AI in Manufacturing
# =============================================

def create_ai_manufacturing_pdf():
    pdf = IndustrialPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # Page 1
    pdf.add_page()
    pdf.add_title("AI in Manufacturing")

    pdf.add_heading("1. Introduction to Smart Manufacturing")
    pdf.add_body(
        "Smart manufacturing, also known as Industry 4.0, represents the fourth industrial revolution characterized "
        "by the integration of artificial intelligence, machine learning, robotics, and data analytics into "
        "manufacturing processes. This transformation enables manufacturers to achieve unprecedented levels of "
        "efficiency, quality, and flexibility.\n\n"
        "The global smart manufacturing market was valued at $254.24 billion in 2024 and is expected to reach "
        "$787.54 billion by 2030, growing at a CAGR of 20.7%. Key drivers include the need for operational "
        "efficiency, demand for mass customization, shortage of skilled labor, and decreasing costs of sensors, "
        "computing power, and AI technologies.\n\n"
        "Industry 4.0 builds upon three previous industrial revolutions: mechanization through water and steam "
        "power (Industry 1.0), mass production and assembly lines using electrical energy (Industry 2.0), and "
        "automation using electronics and IT (Industry 3.0). Industry 5.0 is already emerging, focusing on "
        "human-robot collaboration and sustainable manufacturing."
    )

    pdf.add_heading("2. Machine Learning for Predictive Maintenance")
    pdf.add_subheading("2.1 Overview and Business Impact")
    pdf.add_body(
        "Predictive maintenance (PdM) uses machine learning algorithms to analyze sensor data from equipment "
        "and predict failures before they occur. Unlike preventive maintenance (scheduled at fixed intervals) "
        "or reactive maintenance (repair after failure), predictive maintenance optimizes maintenance timing "
        "based on actual equipment condition.\n\n"
        "Business impact of predictive maintenance:\n"
        "- Reduces unplanned downtime by 30-50%\n"
        "- Extends equipment life by 20-40%\n"
        "- Reduces maintenance costs by 10-40%\n"
        "- Eliminates 70-75% of equipment breakdowns\n"
        "- Improves OEE (Overall Equipment Effectiveness) by 10-20%\n\n"
        "According to McKinsey, predictive maintenance can generate savings of $630 billion per year across "
        "all manufacturing sectors by 2025."
    )

    pdf.add_subheading("2.2 Key Algorithms and Techniques")
    pdf.add_body(
        "Several machine learning approaches are used in predictive maintenance:\n\n"
        "Supervised Learning: Random Forests, Gradient Boosting (XGBoost, LightGBM), and Support Vector Machines "
        "are effective when labeled failure data is available. These models learn patterns from historical failure "
        "events to predict Remaining Useful Life (RUL) or Time-to-Failure (TTF).\n\n"
        "Unsupervised Learning: Autoencoders, Isolation Forests, and DBSCAN clustering detect anomalies in "
        "sensor data without requiring labeled failure examples. These are valuable when failure events are rare "
        "or when new failure modes need to be discovered.\n\n"
        "Deep Learning: Long Short-Term Memory (LSTM) networks and Temporal Convolutional Networks (TCN) excel "
        "at learning patterns in time-series sensor data. Convolutional Neural Networks (CNNs) are applied to "
        "vibration analysis and image-based defect detection. Transformer models are increasingly being used "
        "for multi-sensor fusion and long-range dependency modeling.\n\n"
        "Physics-Informed Machine Learning: Combining domain knowledge (physics of failure) with data-driven "
        "models improves accuracy and interpretability. For example, incorporating fatigue crack growth equations "
        "into neural networks for turbine blade RUL prediction."
    )

    # Page 2
    pdf.add_page()
    pdf.add_heading("3. Computer Vision for Quality Inspection")
    pdf.add_subheading("3.1 Automated Visual Inspection")
    pdf.add_body(
        "Computer vision systems in manufacturing use cameras and AI algorithms to inspect products for defects "
        "at production speed. Modern systems can detect defects as small as 0.01mm with accuracy exceeding 99.5%, "
        "far surpassing human inspectors who typically achieve 80-85% accuracy.\n\n"
        "Common defect types detected by computer vision include surface scratches, cracks, dents, color variations, "
        "dimensional deviations, missing components, incorrect assembly, and contamination. The systems use various "
        "imaging modalities including visible light (2D and 3D), infrared thermography, X-ray, and ultrasonic imaging.\n\n"
        "Key technologies driving automated visual inspection:\n"
        "- Deep learning object detection (YOLO, SSD, Faster R-CNN)\n"
        "- Semantic segmentation (U-Net, DeepLab) for pixel-level defect mapping\n"
        "- Anomaly detection using GANs (Generative Adversarial Networks)\n"
        "- Transfer learning to reduce training data requirements\n"
        "- Edge AI inference on NVIDIA Jetson and Intel Movidius platforms"
    )

    pdf.add_subheading("3.2 Case Studies in Visual Inspection")
    pdf.add_body(
        "BMW: Implemented AI-powered visual inspection across 31 plants. The system uses 200+ cameras to inspect "
        "paint quality, body panel gaps, and component alignment. It detects defects 50ms after they occur and "
        "has reduced quality escapes by 45%.\n\n"
        "Intel: Uses deep learning to inspect semiconductor wafers for micro-defects. Their AI system analyzes "
        "10,000+ images per chip and has improved defect detection rates by 30% while reducing inspection time by 25%.\n\n"
        "Foxconn: Deployed computer vision systems to inspect electronic components during assembly. The system "
        "processes 300 components per minute and detects solder defects, misaligned components, and missing parts "
        "with 99.9% accuracy."
    )

    pdf.add_heading("4. Digital Twins in Manufacturing")
    pdf.add_body(
        "A digital twin is a virtual replica of a physical asset, process, or system that is continuously updated "
        "with real-time data from sensors. In manufacturing, digital twins enable simulation, optimization, and "
        "prediction without disrupting actual production.\n\n"
        "Types of digital twins in manufacturing:\n\n"
        "Product Digital Twin: Virtual model of a product throughout its lifecycle. Used for design optimization, "
        "performance simulation, and field service. Example: Rolls-Royce creates digital twins of jet engines "
        "that process 70TB of data per flight to optimize maintenance and fuel efficiency.\n\n"
        "Process Digital Twin: Virtual representation of the manufacturing process. Used to simulate production "
        "scenarios, optimize parameters, and reduce waste. Example: Siemens uses process digital twins at its "
        "Amberg electronics plant, achieving a 99.99885% quality rate.\n\n"
        "System Digital Twin: Virtual model of an entire factory or supply chain. Used for capacity planning, "
        "logistics optimization, and what-if analysis. Example: Unilever created digital twins of 8 factories, "
        "reducing production planning time by 50% and energy consumption by 20%."
    )

    # Page 3
    pdf.add_page()
    pdf.add_heading("5. Robotics and Autonomous Systems")
    pdf.add_subheading("5.1 Collaborative Robots (Cobots)")
    pdf.add_body(
        "Collaborative robots (cobots) are designed to work safely alongside human workers without physical barriers. "
        "Unlike traditional industrial robots that operate in cages, cobots use force-limiting technology, "
        "vision systems, and proximity sensors to ensure safe human-robot interaction.\n\n"
        "Key specifications and capabilities:\n"
        "- Payload capacity: 0.5 kg to 35 kg depending on model\n"
        "- Reach: 500mm to 1,700mm\n"
        "- Repeatability: +/- 0.01mm to +/- 0.1mm\n"
        "- Force limiting: Configurable from 50N to 250N\n"
        "- Programming: Teach-by-demonstration, visual programming, Python API\n\n"
        "Major cobot manufacturers include Universal Robots (UR3e, UR5e, UR10e, UR16e, UR20, UR30), "
        "FANUC (CRX series), ABB (GoFa, SWIFTI), and KUKA (LBR iiwa).\n\n"
        "Common cobot applications include machine tending, pick and place, assembly, welding, polishing, "
        "packaging, palletizing, quality inspection, and lab automation. The global cobot market is expected "
        "to reach $9.2 billion by 2028."
    )

    pdf.add_subheading("5.2 Autonomous Mobile Robots (AMRs)")
    pdf.add_body(
        "Autonomous Mobile Robots navigate factory floors independently using LiDAR, cameras, and sensor fusion. "
        "Unlike Automated Guided Vehicles (AGVs) that follow fixed paths (magnetic tape, wires), AMRs use "
        "Simultaneous Localization and Mapping (SLAM) to create and update maps of their environment, enabling "
        "dynamic path planning around obstacles.\n\n"
        "AMR applications in manufacturing:\n"
        "- Material transport between workstations (reducing forklift usage by 60%)\n"
        "- Just-in-time parts delivery to assembly lines\n"
        "- Finished goods transport to warehouse\n"
        "- Autonomous inventory counting and management\n"
        "- Cooperative multi-robot logistics\n\n"
        "Leading AMR platforms include MiR (Mobile Industrial Robots), Locus Robotics, 6 River Systems, "
        "Fetch Robotics, and OTTO Motors. Integration with Warehouse Management Systems (WMS) and "
        "Manufacturing Execution Systems (MES) enables end-to-end automation of material flow."
    )

    pdf.add_heading("6. Natural Language Processing in Manufacturing")
    pdf.add_body(
        "NLP applications are transforming how manufacturers interact with data and documentation:\n\n"
        "Maintenance Log Analysis: NLP models extract failure modes, root causes, and corrective actions from "
        "unstructured maintenance records. This converts decades of tribal knowledge into structured, searchable "
        "databases. BERT-based models fine-tuned on industrial text achieve 92% accuracy in failure mode classification.\n\n"
        "Technical Documentation Assistants: Large Language Models (LLMs) power conversational interfaces that "
        "allow operators and engineers to query technical manuals, SOPs, and troubleshooting guides using natural "
        "language. RAG (Retrieval Augmented Generation) systems combine LLM capabilities with domain-specific "
        "knowledge bases for accurate, contextual responses.\n\n"
        "Voice-Controlled Operations: Speech recognition enables hands-free interaction with manufacturing systems. "
        "Operators can use voice commands to query machine status, report defects, log activities, and request "
        "assistance. Industrial-grade noise-canceling and domain-specific vocabulary training ensure accuracy "
        "even in noisy factory environments.\n\n"
        "Automated Report Generation: AI systems automatically generate shift reports, quality summaries, and "
        "compliance documentation by analyzing sensor data, event logs, and production metrics."
    )

    # Page 4
    pdf.add_page()
    pdf.add_heading("7. AI-Driven Supply Chain Optimization")
    pdf.add_body(
        "Artificial intelligence is revolutionizing supply chain management in manufacturing through:\n\n"
        "Demand Forecasting: Deep learning models (LSTMs, Transformers) analyze historical sales data, market "
        "trends, economic indicators, weather patterns, and social media sentiment to forecast demand. AI-powered "
        "forecasting reduces forecast errors by 20-50% compared to traditional statistical methods.\n\n"
        "Inventory Optimization: Reinforcement learning algorithms determine optimal inventory levels, reorder "
        "points, and safety stock quantities across the supply network. Multi-echelon inventory optimization "
        "considers supplier lead times, demand variability, and service level requirements to minimize total "
        "inventory cost while maintaining availability.\n\n"
        "Logistics and Route Optimization: AI-powered routing algorithms optimize delivery routes, load planning, "
        "and warehouse operations. Combinatorial optimization using genetic algorithms and deep reinforcement "
        "learning can reduce transportation costs by 10-15% and delivery times by 20%.\n\n"
        "Supplier Risk Management: NLP models analyze news feeds, financial reports, and social media to assess "
        "supplier risk in real-time. Graph neural networks model supplier relationships and identify potential "
        "single-points-of-failure in the supply network."
    )

    pdf.add_heading("8. Key Performance Metrics")
    pdf.add_body(
        "Essential KPIs for measuring AI impact in manufacturing:\n\n"
        "Overall Equipment Effectiveness (OEE): OEE = Availability x Performance x Quality. World-class OEE is "
        "considered 85% or higher. AI-driven optimization typically improves OEE by 5-15 percentage points.\n\n"
        "Mean Time Between Failures (MTBF): Average time between equipment failures. Predictive maintenance "
        "with AI can increase MTBF by 25-40%.\n\n"
        "Mean Time To Repair (MTTR): Average time to restore equipment after failure. AI-assisted diagnostics "
        "can reduce MTTR by 30-50% through faster root cause identification.\n\n"
        "First Pass Yield (FPY): Percentage of products manufactured correctly without rework. AI quality systems "
        "can improve FPY by 5-10 percentage points.\n\n"
        "Cost Per Unit: Total manufacturing cost divided by units produced. Smart manufacturing initiatives "
        "typically reduce cost per unit by 10-25% through waste reduction and efficiency gains.\n\n"
        "Energy Efficiency: Energy consumed per unit produced. AI-optimized process parameters can reduce "
        "energy consumption by 10-20% while maintaining or improving product quality."
    )

    filepath = os.path.join(OUTPUT_DIR, "AI_in_Manufacturing_Guide.pdf")
    pdf.output(filepath)
    print(f"Created: {filepath}")


# =============================================
# PDF 3: Industrial Safety Standards
# =============================================

def create_safety_standards_pdf():
    pdf = IndustrialPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)

    # Page 1
    pdf.add_page()
    pdf.add_title("Industrial Safety Standards")

    pdf.add_heading("1. Introduction to Industrial Safety")
    pdf.add_body(
        "Industrial safety encompasses the policies, procedures, and technologies designed to protect workers, "
        "equipment, and the environment in industrial settings. The International Labour Organization (ILO) "
        "estimates that approximately 2.3 million workers worldwide die annually from work-related accidents "
        "and diseases, with an additional 340 million occupational accidents and 160 million work-related illnesses.\n\n"
        "The evolution of industrial safety has progressed through several phases: reactive safety (investigating "
        "after incidents), compliance-based safety (following regulations), proactive safety (identifying hazards "
        "before incidents), and now predictive safety (using AI and data analytics to anticipate and prevent "
        "safety events). Modern safety management integrates human factors, engineering controls, administrative "
        "procedures, and technological solutions."
    )

    pdf.add_heading("2. Key Safety Standards and Regulations")
    pdf.add_subheading("2.1 ISO 45001: Occupational Health and Safety")
    pdf.add_body(
        "ISO 45001:2018 is the international standard for occupational health and safety management systems (OHSMS). "
        "It replaced OHSAS 18001 and provides a framework for managing OH&S risks and opportunities. Key elements include:\n\n"
        "- Context of the organization: Understanding internal and external factors\n"
        "- Leadership and worker participation: Top management commitment and consultation\n"
        "- Planning: Hazard identification, risk assessment, and determining controls\n"
        "- Support: Resources, competence, awareness, communication, and documented information\n"
        "- Operation: Operational planning and control, emergency preparedness\n"
        "- Performance evaluation: Monitoring, measurement, internal audit, management review\n"
        "- Improvement: Incident investigation, nonconformity, corrective action, continual improvement\n\n"
        "ISO 45001 uses the Plan-Do-Check-Act (PDCA) cycle and is designed to integrate with other management "
        "systems like ISO 9001 (Quality) and ISO 14001 (Environmental)."
    )

    pdf.add_subheading("2.2 IEC 61508: Functional Safety")
    pdf.add_body(
        "IEC 61508 is the foundational standard for functional safety of electrical/electronic/programmable "
        "electronic (E/E/PE) safety-related systems. It introduces the concept of Safety Integrity Levels (SIL), "
        "which define the required reliability of safety functions:\n\n"
        "SIL 1: Probability of Failure on Demand (PFD) 0.1 to 0.01 (risk reduction factor 10-100)\n"
        "SIL 2: PFD 0.01 to 0.001 (risk reduction factor 100-1,000)\n"
        "SIL 3: PFD 0.001 to 0.0001 (risk reduction factor 1,000-10,000)\n"
        "SIL 4: PFD 0.0001 to 0.00001 (risk reduction factor 10,000-100,000)\n\n"
        "Sector-specific derivatives of IEC 61508 include:\n"
        "- IEC 61511: Process industries (oil, gas, chemical)\n"
        "- IEC 62061: Machinery safety\n"
        "- ISO 26262: Automotive functional safety\n"
        "- EN 50128/50129: Railway applications\n"
        "- DO-178C/DO-254: Aviation (software/hardware)"
    )

    # Page 2
    pdf.add_page()
    pdf.add_subheading("2.3 OSHA Standards (United States)")
    pdf.add_body(
        "The Occupational Safety and Health Administration (OSHA) enforces workplace safety standards in the US. "
        "Key standards for industrial environments include:\n\n"
        "29 CFR 1910.147 - Lockout/Tagout (LOTO): Control of hazardous energy during maintenance. Requires "
        "written procedures, employee training, and periodic inspections. Violations are among the top 10 most "
        "cited OSHA standards annually.\n\n"
        "29 CFR 1910.119 - Process Safety Management (PSM): Applies to facilities handling highly hazardous "
        "chemicals. Requires Process Hazard Analysis (PHA), operating procedures, mechanical integrity programs, "
        "management of change, and emergency planning.\n\n"
        "29 CFR 1910.146 - Permit-Required Confined Spaces: Defines entry procedures for spaces with hazardous "
        "atmospheres, engulfment hazards, or other serious physical hazards. Requires atmospheric testing, "
        "ventilation, attendants, and rescue procedures.\n\n"
        "29 CFR 1910.1200 - Hazard Communication (HazCom): Requires chemical manufacturers and employers to "
        "evaluate chemical hazards and provide information through Safety Data Sheets (SDS), labels, and training. "
        "Aligns with the Globally Harmonized System (GHS) of Classification and Labelling."
    )

    pdf.add_heading("3. Hierarchy of Controls")
    pdf.add_body(
        "The Hierarchy of Controls is the fundamental framework for managing workplace hazards, listed from "
        "most effective to least effective:\n\n"
        "1. Elimination: Physically removing the hazard. Example: Redesigning a process to eliminate a "
        "hazardous chemical, removing a pinch point in machinery design.\n\n"
        "2. Substitution: Replacing the hazard with something less dangerous. Example: Using water-based "
        "solvents instead of petroleum-based ones, replacing manual lifting with automated material handling.\n\n"
        "3. Engineering Controls: Isolating people from the hazard through physical modifications. Examples: "
        "Machine guarding, ventilation systems, noise enclosures, interlocked safety gates, light curtains, "
        "emergency stop systems, and pressure relief valves.\n\n"
        "4. Administrative Controls: Changing the way people work through policies and procedures. Examples: "
        "Job rotation, standard operating procedures (SOPs), permit-to-work systems, safety training programs, "
        "warning signs, and scheduling high-risk work during low-traffic periods.\n\n"
        "5. Personal Protective Equipment (PPE): Protecting individual workers with equipment worn on the body. "
        "Examples: Hard hats, safety glasses, hearing protection, respirators, gloves, fall protection harnesses, "
        "and chemical-resistant clothing. PPE is considered the last line of defense."
    )

    # Page 3
    pdf.add_page()
    pdf.add_heading("4. Safety Instrumented Systems (SIS)")
    pdf.add_body(
        "A Safety Instrumented System is an engineered system designed to bring a process to a safe state when "
        "predetermined conditions are violated. SIS components include:\n\n"
        "Sensors (Input): Process variable transmitters (pressure, temperature, level, flow), gas detectors, "
        "flame detectors, and position switches that detect abnormal conditions.\n\n"
        "Logic Solver: Safety PLCs or dedicated safety controllers (e.g., Triconex, HIMA, Yokogawa ProSafe-RS) "
        "that process inputs according to defined safety logic. These use redundant architectures (1oo2, 2oo3, "
        "2oo4) to achieve required SIL levels.\n\n"
        "Final Elements (Output): Safety valves (shutdown valves, relief valves), circuit breakers, motor "
        "starters, and alarms that execute the safe shutdown action.\n\n"
        "SIS Design Principles:\n"
        "- Independence: SIS must be separate from the Basic Process Control System (BPCS)\n"
        "- Redundancy: Critical components are duplicated to avoid single points of failure\n"
        "- Diversity: Using different technologies reduces common-cause failures\n"
        "- Fail-safe design: System defaults to safe state on component failure\n"
        "- Proof testing: Regular testing verifies SIS functionality (test intervals determined by SIL requirements)"
    )

    pdf.add_heading("5. AI Applications in Industrial Safety")
    pdf.add_body(
        "Artificial intelligence is transforming industrial safety through several key applications:\n\n"
        "Computer Vision for PPE Compliance: AI-powered camera systems detect whether workers are wearing "
        "required PPE (hard hats, safety vests, goggles, gloves). Systems using YOLO and Faster R-CNN can "
        "monitor multiple workers simultaneously with 95%+ accuracy and send real-time alerts for violations.\n\n"
        "Predictive Safety Analytics: Machine learning models analyze near-miss reports, incident data, "
        "environmental conditions, worker schedules, and equipment status to predict safety risks. Studies "
        "show that predictive models can identify 70% of high-risk situations before incidents occur.\n\n"
        "Wearable Safety Sensors: IoT-enabled wearables monitor worker vital signs (heart rate, body temperature, "
        "fatigue indicators), environmental exposure (noise, chemicals, radiation), and location (proximity to "
        "hazards, lone worker monitoring). AI algorithms process this data to identify early warning signs.\n\n"
        "Digital Permit-to-Work Systems: AI-assisted systems automate hazard assessment, control measure selection, "
        "and conflict detection for work permits. Natural language processing reviews job descriptions and "
        "automatically identifies relevant hazards and required controls.\n\n"
        "Virtual Reality Safety Training: VR simulations allow workers to experience hazardous scenarios safely. "
        "AI adapts training scenarios based on individual performance, reinforcing weak areas. Studies show "
        "VR safety training improves hazard recognition by 40% compared to classroom training."
    )

    pdf.add_heading("6. Emergency Response Planning")
    pdf.add_body(
        "Effective emergency response in industrial facilities requires comprehensive planning:\n\n"
        "Risk Assessment: Identify potential emergencies (fires, explosions, chemical releases, natural disasters, "
        "cyberattacks) and assess their likelihood and consequences. Use Bow-Tie analysis, HAZOP studies, and "
        "quantitative risk analysis to evaluate scenarios.\n\n"
        "Emergency Response Teams: Establish and train emergency response teams with defined roles for incident "
        "commander, operations section, planning section, logistics section, and communications. Regular drills "
        "and tabletop exercises ensure readiness.\n\n"
        "Evacuation Procedures: Define primary and alternate evacuation routes, assembly points, and accounting "
        "procedures. Consider mobility impairments, shift schedules, and contractor personnel. Use smart building "
        "systems for dynamic evacuation routing based on the emergency location.\n\n"
        "Communication Systems: Implement redundant communication systems including public address, two-way radios, "
        "mass notification systems, and emergency notification apps. Establish protocols for internal notification, "
        "regulatory reporting, and public communication."
    )

    filepath = os.path.join(OUTPUT_DIR, "Industrial_Safety_Standards_Guide.pdf")
    pdf.output(filepath)
    print(f"Created: {filepath}")


# =============================================
# Generate all PDFs
# =============================================

if __name__ == "__main__":
    print("Generating Industrial Knowledge PDFs...\n")
    create_iiot_cybersecurity_pdf()
    create_ai_manufacturing_pdf()
    create_safety_standards_pdf()
    print(f"\nAll PDFs generated in '{OUTPUT_DIR}/' directory!")
    print("You can now upload these PDFs through the app interface.")
