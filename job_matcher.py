# job_matcher.py
import re

# General vocabulary of skills the application knows how to recognize.
# This is NOT tied to any single job - it's just what we can detect.

SKILL_VOCABULARY = [

    # ==========================================
    # 1. PROGRAMMING LANGUAGES
    # ==========================================
    "Python", "Java", "C", "C++", "C#", "JavaScript",
    "TypeScript", "PHP", "Ruby", "Go", "Golang", "Rust",
    "Swift", "Kotlin", "Dart", "R", "MATLAB", "Scala",
    "Perl", "Bash", "Shell Scripting", "PowerShell",
    "Assembly Language", "Objective-C", "Groovy", "Lua",
    "Haskell", "Elixir", "Erlang", "Fortran", "COBOL",
    "Julia", "SQL", "PL/SQL", "T-SQL",

    # ==========================================
    # 2. WEB DEVELOPMENT
    # ==========================================
    "HTML", "HTML5", "CSS", "CSS3", "JavaScript",
    "React", "React.js", "Angular", "Vue.js", "Next.js",
    "Nuxt.js", "Node.js", "Express.js", "Django",
    "Flask", "FastAPI", "Spring Boot", "Spring Framework",
    "ASP.NET", ".NET", "Laravel", "Ruby on Rails",
    "Bootstrap", "Tailwind CSS", "jQuery", "SASS",
    "LESS", "Webpack", "Vite", "REST API", "RESTful APIs",
    "GraphQL", "WebSockets", "AJAX", "JSON", "XML",
    "Responsive Web Design", "Progressive Web Apps",
    "Web Development", "Frontend Development",
    "Backend Development", "Full Stack Development",

    # ==========================================
    # 3. MOBILE DEVELOPMENT
    # ==========================================
    "Android Development", "iOS Development",
    "React Native", "Flutter", "Xamarin",
    "Jetpack Compose", "SwiftUI", "Android Studio",
    "Kotlin Multiplatform", "Mobile App Development",

    # ==========================================
    # 4. DATA ANALYTICS
    # ==========================================
    "Data Analysis", "Data Analytics", "Data Cleaning",
    "Data Wrangling", "Data Visualization",
    "Exploratory Data Analysis", "Statistical Analysis",
    "Business Intelligence", "Data Interpretation",
    "Data Reporting", "Dashboard Development",
    "Microsoft Excel", "Advanced Excel", "Google Sheets",
    "Pivot Tables", "VLOOKUP", "XLOOKUP",
    "Power Query", "Power Pivot", "Power BI",
    "Tableau", "Looker", "Looker Studio",
    "Qlik Sense", "DAX", "SSRS", "Google Analytics",
    "KPI Reporting", "MIS Reporting",

    # ==========================================
    # 5. DATABASES
    # ==========================================
    "MySQL", "PostgreSQL", "MongoDB", "SQLite",
    "Oracle Database", "Microsoft SQL Server",
    "Redis", "Cassandra", "DynamoDB", "Firebase",
    "MariaDB", "Neo4j", "Elasticsearch", "CouchDB",
    "Database Management", "Database Design",
    "Database Administration", "Database Optimization",
    "Data Modeling", "Data Warehousing",

    # ==========================================
    # 6. DATA ENGINEERING
    # ==========================================
    "ETL", "ELT", "Apache Spark", "PySpark",
    "Apache Kafka", "Apache Airflow", "Hadoop",
    "Apache Hive", "Apache Flink", "Databricks",
    "Snowflake", "BigQuery", "Amazon Redshift",
    "Azure Data Factory", "Data Pipelines",
    "Data Integration", "Data Migration",
    "Data Lake", "Data Lakehouse", "Data Warehouse",
    "Stream Processing", "Batch Processing",

    # ==========================================
    # 7. ARTIFICIAL INTELLIGENCE AND ML
    # ==========================================
    "Artificial Intelligence", "Machine Learning",
    "Deep Learning", "Supervised Learning",
    "Unsupervised Learning", "Reinforcement Learning",
    "Natural Language Processing", "NLP",
    "Computer Vision", "Generative AI",
    "Large Language Models", "LLM",
    "Retrieval Augmented Generation", "RAG",
    "Prompt Engineering", "Fine Tuning",
    "Transfer Learning", "Neural Networks",
    "Convolutional Neural Networks", "CNN",
    "Recurrent Neural Networks", "RNN",
    "Long Short Term Memory", "LSTM",
    "Transformers", "Attention Mechanism",
    "BERT", "GPT", "Hugging Face",
    "LangChain", "LlamaIndex", "OpenAI API",
    "Vector Databases", "FAISS", "ChromaDB",
    "Pinecone", "Semantic Search", "Embeddings",
    "AI Agents", "Agentic AI", "Speech Recognition",
    "Text Classification", "Sentiment Analysis",
    "Named Entity Recognition", "Object Detection",
    "Image Classification", "Recommendation Systems",
    "Anomaly Detection", "Predictive Modeling",
    "Predictive Maintenance", "Time Series Forecasting",
    "Feature Engineering", "Feature Selection",
    "Model Training", "Model Deployment",
    "Model Evaluation", "Hyperparameter Tuning",
    "Scikit-learn", "TensorFlow", "PyTorch",
    "Keras", "OpenCV", "XGBoost", "LightGBM",
    "CatBoost", "Pandas", "NumPy", "SciPy",
    "Matplotlib", "Seaborn", "Plotly", "SHAP",
    "MLflow", "Weights and Biases",

    # ==========================================
    # 8. CLOUD COMPUTING
    # ==========================================
    "Cloud Computing", "Amazon Web Services", "AWS",
    "Microsoft Azure", "Azure", "Google Cloud Platform",
    "GCP", "AWS EC2", "AWS S3", "AWS Lambda",
    "AWS RDS", "Azure Functions", "Azure DevOps",
    "Google Cloud Storage", "Cloud Architecture",
    "Cloud Security", "Cloud Deployment",
    "Serverless Computing", "Cloud Infrastructure",

    # ==========================================
    # 9. DEVOPS AND INFRASTRUCTURE
    # ==========================================
    "DevOps", "Docker", "Kubernetes", "Jenkins",
    "Git", "GitHub", "GitLab", "Bitbucket",
    "CI/CD", "Continuous Integration",
    "Continuous Deployment", "Terraform",
    "Ansible", "Puppet", "Chef", "Vagrant",
    "Linux", "Ubuntu", "CentOS", "Unix",
    "Nginx", "Apache", "Prometheus", "Grafana",
    "ELK Stack", "Log Management", "Monitoring",
    "Infrastructure as Code", "Shell Scripting",

    # ==========================================
    # 10. CYBERSECURITY
    # ==========================================
    "Cybersecurity", "Information Security",
    "Network Security", "Application Security",
    "Cloud Security", "Ethical Hacking",
    "Penetration Testing", "Vulnerability Assessment",
    "Vulnerability Management", "Security Auditing",
    "Digital Forensics", "Incident Response",
    "Threat Intelligence", "Malware Analysis",
    "Cryptography", "Encryption", "Firewall",
    "SIEM", "Splunk", "Wireshark", "Nmap",
    "Metasploit", "Burp Suite", "OWASP",
    "OWASP Top 10", "Kali Linux", "SOC",
    "Identity and Access Management", "IAM",
    "Risk Assessment", "Security Operations",
    "Security Information and Event Management",

    # ==========================================
    # 11. NETWORKING
    # ==========================================
    "Computer Networks", "Networking",
    "TCP/IP", "DNS", "DHCP", "HTTP", "HTTPS",
    "FTP", "SSH", "VPN", "LAN", "WAN",
    "Routing", "Switching", "Subnetting",
    "Cisco", "CCNA", "Network Administration",
    "Network Troubleshooting", "Load Balancing",
    "Network Configuration",

    # ==========================================
    # 12. SOFTWARE ENGINEERING
    # ==========================================
    "Software Development", "Software Engineering",
    "Object Oriented Programming", "OOP",
    "Data Structures", "Algorithms",
    "Data Structures and Algorithms", "DSA",
    "Design Patterns", "Microservices",
    "System Design", "Distributed Systems",
    "Multithreading", "Concurrency",
    "API Development", "API Integration",
    "Software Architecture", "Debugging",
    "Code Optimization", "Version Control",
    "Agile Methodology", "Scrum", "Kanban",
    "Software Development Life Cycle", "SDLC",

    # ==========================================
    # 13. SOFTWARE TESTING AND QA
    # ==========================================
    "Software Testing", "Quality Assurance",
    "Manual Testing", "Automation Testing",
    "Unit Testing", "Integration Testing",
    "System Testing", "Regression Testing",
    "Performance Testing", "Load Testing",
    "Stress Testing", "API Testing",
    "Security Testing", "Test Automation",
    "Selenium", "Playwright", "Cypress",
    "Pytest", "JUnit", "TestNG",
    "Postman", "JMeter", "Appium",
    "Bug Tracking", "Test Case Design",
    "Test Planning", "Quality Control",

    # ==========================================
    # 14. UI/UX AND DESIGN
    # ==========================================
    "UI Design", "UX Design", "UI/UX Design",
    "User Research", "Wireframing", "Prototyping",
    "Figma", "Adobe XD", "Sketch",
    "Adobe Photoshop", "Adobe Illustrator",
    "Adobe InDesign", "Canva",
    "Interaction Design", "Visual Design",
    "Graphic Design", "Design Thinking",
    "Usability Testing", "Information Architecture",

    # ==========================================
    # 15. ELECTRONICS AND ELECTRICAL
    # ==========================================
    "Electrical Engineering", "Electronics Engineering",
    "Embedded Systems", "Internet of Things", "IoT",
    "Microcontrollers", "Microprocessors",
    "Arduino", "Raspberry Pi", "ESP32",
    "PCB Design", "Circuit Design",
    "Digital Electronics", "Analog Electronics",
    "Power Electronics", "VLSI",
    "Verilog", "VHDL", "FPGA",
    "MATLAB Simulink", "PLC Programming",
    "SCADA", "Control Systems",
    "Signal Processing", "Digital Signal Processing",
    "Power Systems", "Electrical Machines",
    "AutoCAD Electrical", "Proteus",
    "Multisim", "Altium Designer",

    # ==========================================
    # 16. MECHANICAL ENGINEERING
    # ==========================================
    "Mechanical Engineering", "Thermodynamics",
    "Fluid Mechanics", "Heat Transfer",
    "Machine Design", "Manufacturing Processes",
    "Robotics", "Automation", "Mechatronics",
    "SolidWorks", "AutoCAD", "CATIA",
    "ANSYS", "Creo", "Fusion 360",
    "Finite Element Analysis", "FEA",
    "Computational Fluid Dynamics", "CFD",
    "CNC Machining", "3D Printing",
    "Additive Manufacturing", "GD&T",
    "Engineering Drawing", "Product Design",
    "Quality Engineering", "Maintenance Engineering",

    # ==========================================
    # 17. CIVIL ENGINEERING
    # ==========================================
    "Civil Engineering", "Structural Engineering",
    "Geotechnical Engineering", "Transportation Engineering",
    "Construction Management", "Surveying",
    "Quantity Surveying", "Estimation",
    "AutoCAD Civil 3D", "Revit", "STAAD Pro",
    "ETABS", "Primavera P6", "MS Project",
    "Building Information Modeling", "BIM",
    "Concrete Technology", "Structural Analysis",
    "Project Planning", "Site Management",

    # ==========================================
    # 18. CHEMICAL AND BIOTECH ENGINEERING
    # ==========================================
    "Chemical Engineering", "Process Engineering",
    "Process Optimization", "Process Control",
    "Chemical Process Simulation", "Aspen Plus",
    "Aspen HYSYS", "Biotechnology",
    "Bioinformatics", "Genomics", "Proteomics",
    "Molecular Biology", "Microbiology",
    "Genetic Engineering", "Bioprocess Engineering",
    "Laboratory Techniques", "Chromatography",
    "Spectroscopy", "Quality Control",

    # ==========================================
    # 19. AUTOMOTIVE AND AEROSPACE
    # ==========================================
    "Automotive Engineering", "Aerospace Engineering",
    "Aerodynamics", "Vehicle Dynamics",
    "Automotive Design", "Electric Vehicles",
    "EV Technology", "Battery Management Systems",
    "BMS", "Autonomous Vehicles",
    "Aircraft Design", "Propulsion Systems",
    "Flight Mechanics", "Avionics",

    # ==========================================
    # 20. PROJECT AND OPERATIONS MANAGEMENT
    # ==========================================
    "Project Management", "Program Management",
    "Product Management", "Operations Management",
    "Project Planning", "Project Scheduling",
    "Resource Management", "Risk Management",
    "Stakeholder Management", "Team Management",
    "Process Improvement", "Process Optimization",
    "Lean Management", "Six Sigma",
    "Lean Six Sigma", "Root Cause Analysis",
    "Agile Project Management", "PMP",
    "Business Process Management", "BPM",
    "Supply Chain Management", "Logistics",
    "Inventory Management", "Procurement",
    "Vendor Management", "Quality Management",

    # ==========================================
    # 21. BUSINESS AND MANAGEMENT
    # ==========================================
    "Business Analysis", "Business Development",
    "Business Strategy", "Strategic Planning",
    "Market Research", "Competitive Analysis",
    "Business Intelligence", "Requirements Gathering",
    "Requirements Analysis", "Process Mapping",
    "Business Process Modeling", "Documentation",
    "Client Management", "Relationship Management",
    "Customer Relationship Management", "CRM",
    "Sales Operations", "Revenue Management",
    "Decision Making", "Problem Solving",

    # ==========================================
    # 22. FINANCE AND ACCOUNTING
    # ==========================================
    "Financial Analysis", "Financial Modeling",
    "Financial Planning", "Financial Reporting",
    "Financial Forecasting", "Budgeting",
    "Accounting", "Bookkeeping", "Auditing",
    "Taxation", "Corporate Finance",
    "Investment Analysis", "Portfolio Management",
    "Risk Analysis", "Cost Accounting",
    "Management Accounting", "Accounts Payable",
    "Accounts Receivable", "GST",
    "Tally", "QuickBooks", "SAP FICO",
    "Capital Markets", "Equity Research",
    "Valuation", "Excel Financial Modeling",

    # ==========================================
    # 23. HUMAN RESOURCES
    # ==========================================
    "Human Resource Management", "HR Management",
    "Talent Acquisition", "Recruitment",
    "Technical Recruitment", "Employee Engagement",
    "Employee Relations", "Payroll Management",
    "Performance Management", "Training and Development",
    "Learning and Development", "HR Analytics",
    "Workforce Planning", "Onboarding",
    "Applicant Tracking Systems", "ATS",
    "HR Operations", "Compensation and Benefits",

    # ==========================================
    # 24. MARKETING AND SALES
    # ==========================================
    "Digital Marketing", "Content Marketing",
    "Social Media Marketing", "Email Marketing",
    "Search Engine Optimization", "SEO",
    "Search Engine Marketing", "SEM",
    "Pay Per Click", "PPC", "Google Ads",
    "Meta Ads", "Affiliate Marketing",
    "Influencer Marketing", "Brand Management",
    "Marketing Analytics", "Marketing Strategy",
    "Lead Generation", "Sales Management",
    "B2B Sales", "B2C Sales", "Copywriting",
    "Content Creation", "Campaign Management",
    "Google Analytics", "HubSpot", "Salesforce",

    # ==========================================
    # 25. CUSTOMER SERVICE
    # ==========================================
    "Customer Service", "Customer Support",
    "Customer Success", "Customer Experience",
    "Technical Support", "Help Desk Support",
    "Call Center Operations", "Ticket Management",
    "Conflict Resolution", "Complaint Handling",
    "Customer Retention", "Client Communication",

    # ==========================================
    # 26. COMMUNICATION AND SOFT SKILLS
    # ==========================================
    "Communication Skills", "Written Communication",
    "Verbal Communication", "Presentation Skills",
    "Public Speaking", "Leadership",
    "Teamwork", "Collaboration",
    "Critical Thinking", "Analytical Thinking",
    "Time Management", "Adaptability",
    "Creativity", "Attention to Detail",
    "Decision Making", "Negotiation",
    "Conflict Management", "Interpersonal Skills",
    "Emotional Intelligence", "Work Ethic",
    "Multitasking", "Organization Skills",

    # ==========================================
    # 27. RESEARCH AND ACADEMICS
    # ==========================================
    "Research Methodology", "Technical Writing",
    "Scientific Writing", "Academic Writing",
    "Literature Review", "Data Collection",
    "Experimental Design", "Statistical Modeling",
    "Research Analysis", "Report Writing",
    "Patent Research", "Scientific Research",

    # ==========================================
    # 28. ERP AND ENTERPRISE SOFTWARE
    # ==========================================
    "SAP", "SAP ERP", "SAP ABAP",
    "SAP MM", "SAP SD", "SAP HANA",
    "Oracle ERP", "Microsoft Dynamics",
    "Salesforce", "ServiceNow",
    "Workday", "Zoho CRM",
    "Enterprise Resource Planning", "ERP",

    # ==========================================
    # 29. HEALTHCARE AND MEDICAL
    # ==========================================
    "Healthcare Management", "Medical Coding",
    "Medical Billing", "Clinical Research",
    "Healthcare Analytics", "Electronic Health Records",
    "EHR", "HL7", "FHIR",
    "HIPAA Compliance", "Pharmacovigilance",
    "Clinical Data Management", "Medical Documentation",

    # ==========================================
    # 30. LEGAL AND COMPLIANCE
    # ==========================================
    "Legal Research", "Contract Management",
    "Regulatory Compliance", "GDPR",
    "Data Privacy", "Risk Compliance",
    "Corporate Governance", "Legal Documentation",
    "Intellectual Property", "Patent Law",
    "Know Your Customer", "KYC",
    "Anti Money Laundering", "AML",
]

def extract_skills_from_text(text):
    """
    Scan any text (job description OR resume text) and return the
    standardized skill names (from SKILL_VOCABULARY) found in it.

    Case-insensitive. Multi-word skills are kept intact because we
    check for the whole phrase, not split words.

    Unlike simple substring checking (skill in text), this makes sure
    the skill appears as its own standalone word/phrase, not glued to
    other letters or digits. This avoids false positives such as
    "NLP" matching inside "UNLPacked", or "Java" matching inside
    "JavaScript".
    """
    text_lower = text.lower()
    found_skills = []

    for skill in SKILL_VOCABULARY:
        skill_lower = skill.lower()

        # Build a pattern that requires the skill to NOT be directly
        # touching a letter or digit on either side.
        # (?<![a-z0-9]) = nothing alphanumeric right before the skill
        # (?![a-z0-9])  = nothing alphanumeric right after the skill
        # This works for normal words ("java") AND symbol-based skills
        # ("c++") where a \b word-boundary wouldn't behave correctly.
        pattern = r'(?<![a-z0-9])' + re.escape(skill_lower) + r'(?![a-z0-9])'

        if re.search(pattern, text_lower):
            found_skills.append(skill)

    return found_skills


def match_resume_with_job(parsed_resume, job_description):
    # Step 1: figure out what this specific job actually requires
    required_skills = extract_skills_from_text(job_description)

    # Handle the case where no recognizable skills were found in the job description
    if not required_skills:
        return {
            "score": 0.0,
            "required_skills": [],
            "matched_skills": [],
            "missing_skills": [],
        }

    # Step 2: compare against resume skills (case-insensitive)
    resume_skills_lower = set(skill.lower() for skill in parsed_resume['skills'])
    matched_skills = [skill for skill in required_skills if skill.lower() in resume_skills_lower]
    missing_skills = [skill for skill in required_skills if skill not in matched_skills]

    # Step 3: calculate score
    match_score = (len(matched_skills) / len(required_skills)) * 100

    return {
        "score": round(match_score, 2),
        "required_skills": required_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
    }