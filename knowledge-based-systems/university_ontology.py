"""University ontology (RDF/RDFS) - graph-building code taken from university_ontology_rdf.ipynb (cell 1), queries removed."""
from rdflib import Graph, Namespace, RDF, RDFS, Literal, URIRef
g = Graph()
AIU = Namespace("http://example.edu/university#")
g.bind("aiu", AIU)

# ─────────────────────────────────────────
# CLASSES
# ─────────────────────────────────────────
g.add((AIU.Person,          RDF.type, RDFS.Class))
g.add((AIU.Course,          RDF.type, RDFS.Class))
g.add((AIU.Department,      RDF.type, RDFS.Class))
g.add((AIU.Faculty,         RDF.type, RDFS.Class))
g.add((AIU.Enrollment,      RDF.type, RDFS.Class))  

# subclasses of Person
g.add((AIU.Student,         RDF.type, RDFS.Class))
g.add((AIU.Doctor,          RDF.type, RDFS.Class))
g.add((AIU.Student,         RDFS.subClassOf, AIU.Person))
g.add((AIU.Doctor,          RDFS.subClassOf, AIU.Person))

# subclasses of Course
g.add((AIU.MandatoryCourse, RDF.type, RDFS.Class))
g.add((AIU.ElectiveCourse,  RDF.type, RDFS.Class))
g.add((AIU.MandatoryCourse, RDFS.subClassOf, AIU.Course))
g.add((AIU.ElectiveCourse,  RDFS.subClassOf, AIU.Course))

g.add((AIU.Department,      RDFS.subClassOf, AIU.Faculty))

# PROPERTIES
g.add((AIU.enrolledIn,          RDF.type,    RDF.Property))
g.add((AIU.enrolledIn,          RDFS.domain, AIU.Enrollment))
g.add((AIU.enrolledIn,          RDFS.range,  AIU.Course))

g.add((AIU.enrolledStudent,     RDF.type,    RDF.Property))
g.add((AIU.enrolledStudent,     RDFS.domain, AIU.Enrollment))
g.add((AIU.enrolledStudent,     RDFS.range,  AIU.Student))

g.add((AIU.hasGrade,            RDF.type,    RDF.Property))
g.add((AIU.hasGrade,            RDFS.domain, AIU.Enrollment))
g.add((AIU.hasGrade,            RDFS.range,  RDFS.Literal))

g.add((AIU.teaches,             RDF.type,    RDF.Property))
g.add((AIU.teaches,             RDFS.domain, AIU.Doctor))
g.add((AIU.teaches,             RDFS.range,  AIU.Course))

g.add((AIU.belongsToDepartment, RDF.type,    RDF.Property))
g.add((AIU.belongsToDepartment, RDFS.domain, AIU.Person))
g.add((AIU.belongsToDepartment, RDFS.range,  AIU.Department))

g.add((AIU.hasPrerequisite,     RDF.type,    RDF.Property))
g.add((AIU.hasPrerequisite,     RDFS.domain, AIU.Course))
g.add((AIU.hasPrerequisite,     RDFS.range,  AIU.Course))

g.add((AIU.hasCredits,          RDF.type,    RDF.Property))
g.add((AIU.hasCredits,          RDFS.domain, AIU.Course))
g.add((AIU.hasCredits,          RDFS.range,  RDFS.Literal))

g.add((AIU.hasEmail,            RDF.type,    RDF.Property))
g.add((AIU.hasEmail,            RDFS.domain, AIU.Person))
g.add((AIU.hasEmail,            RDFS.range,  RDFS.Literal))

g.add((AIU.supervisedBy,        RDF.type,    RDF.Property))
g.add((AIU.supervisedBy,        RDFS.domain, AIU.Student))
g.add((AIU.supervisedBy,        RDFS.range,  AIU.Doctor))

# DEPARTMENTS
g.add((AIU.AI_Department,      RDF.type, AIU.Department))
g.add((AIU.SW_Department,      RDF.type, AIU.Department))
g.add((AIU.Network_Department, RDF.type, AIU.Department))

# COURSES
g.add((AIU.KnowledgeBasedSystems,   RDF.type,       AIU.MandatoryCourse))
g.add((AIU.KnowledgeBasedSystems,   AIU.hasCredits, Literal(3)))

g.add((AIU.ComputerNetworks,        RDF.type,       AIU.MandatoryCourse))
g.add((AIU.ComputerNetworks,        AIU.hasCredits, Literal(3)))

g.add((AIU.ArtificialIntelligence,  RDF.type,       AIU.MandatoryCourse))
g.add((AIU.ArtificialIntelligence,  AIU.hasCredits, Literal(3)))

g.add((AIU.ExpertSystems,           RDF.type,       AIU.ElectiveCourse))
g.add((AIU.ExpertSystems,           AIU.hasCredits, Literal(3)))

g.add((AIU.MultimediaSystems,       RDF.type,       AIU.MandatoryCourse))
g.add((AIU.MultimediaSystems,       AIU.hasCredits, Literal(3)))

g.add((AIU.DatabaseSystems,         RDF.type,       AIU.MandatoryCourse))
g.add((AIU.DatabaseSystems,         AIU.hasCredits, Literal(3)))

g.add((AIU.KDD,                     RDF.type,       AIU.ElectiveCourse))
g.add((AIU.KDD,                     AIU.hasCredits, Literal(3)))

# Prerequisites
g.add((AIU.ExpertSystems,          AIU.hasPrerequisite, AIU.ArtificialIntelligence))
g.add((AIU.KnowledgeBasedSystems,  AIU.hasPrerequisite, AIU.ExpertSystems))
g.add((AIU.ArtificialIntelligence, AIU.hasPrerequisite, AIU.DatabaseSystems))

# DOCTORS
g.add((AIU.Dr_Raghad, RDF.type,               AIU.Doctor))
g.add((AIU.Dr_Raghad, AIU.belongsToDepartment, AIU.AI_Department))
g.add((AIU.Dr_Raghad, AIU.hasEmail,            Literal("R@example.edu")))
g.add((AIU.Dr_Raghad, AIU.teaches,             AIU.KnowledgeBasedSystems))
g.add((AIU.Dr_Raghad, AIU.teaches,             AIU.ExpertSystems))
g.add((AIU.Dr_Raghad, AIU.teaches,             AIU.ArtificialIntelligence))
g.add((AIU.Dr_Raghad, AIU.teaches,             AIU.KDD))

g.add((AIU.Dr_Ahmad,  RDF.type,               AIU.Doctor))
g.add((AIU.Dr_Ahmad,  AIU.belongsToDepartment, AIU.Network_Department))
g.add((AIU.Dr_Ahmad,  AIU.hasEmail,            Literal("ahmad@example.edu")))
g.add((AIU.Dr_Ahmad,  AIU.teaches,             AIU.DatabaseSystems))
g.add((AIU.Dr_Ahmad,  AIU.teaches,             AIU.ComputerNetworks))

g.add((AIU.Dr_Raoof,  RDF.type,               AIU.Doctor))
g.add((AIU.Dr_Raoof,  AIU.belongsToDepartment, AIU.SW_Department))
g.add((AIU.Dr_Raoof,  AIU.hasEmail,            Literal("raoof@example.edu")))
g.add((AIU.Dr_Raoof,  AIU.teaches,             AIU.MultimediaSystems))

# STUDENTS 
g.add((AIU.Mohammad, RDF.type,               AIU.Student))
g.add((AIU.Mohammad, AIU.belongsToDepartment, AIU.AI_Department))
g.add((AIU.Mohammad, AIU.hasEmail,            Literal("mohammad@student.example.edu")))
g.add((AIU.Mohammad, AIU.supervisedBy,        AIU.Dr_Raghad))

g.add((AIU.Enroll_Mohammad_KBS, RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Mohammad_KBS, AIU.enrolledStudent,  AIU.Mohammad))
g.add((AIU.Enroll_Mohammad_KBS, AIU.enrolledIn,       AIU.KnowledgeBasedSystems))
g.add((AIU.Enroll_Mohammad_KBS, AIU.hasGrade,         Literal("B+")))

g.add((AIU.Enroll_Mohammad_ES,  RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Mohammad_ES,  AIU.enrolledStudent,  AIU.Mohammad))
g.add((AIU.Enroll_Mohammad_ES,  AIU.enrolledIn,       AIU.ExpertSystems))
g.add((AIU.Enroll_Mohammad_ES,  AIU.hasGrade,         Literal("A-")))

g.add((AIU.Enroll_Mohammad_MM,  RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Mohammad_MM,  AIU.enrolledStudent,  AIU.Mohammad))
g.add((AIU.Enroll_Mohammad_MM,  AIU.enrolledIn,       AIU.MultimediaSystems))
g.add((AIU.Enroll_Mohammad_MM,  AIU.hasGrade,         Literal("B")))

# ── Sami ──
g.add((AIU.Sami, RDF.type,               AIU.Student))
g.add((AIU.Sami, AIU.belongsToDepartment, AIU.AI_Department))
g.add((AIU.Sami, AIU.hasEmail,            Literal("sami@student.example.edu")))
g.add((AIU.Sami, AIU.supervisedBy,        AIU.Dr_Raghad))

g.add((AIU.Enroll_Sami_KBS, RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Sami_KBS, AIU.enrolledStudent,  AIU.Sami))
g.add((AIU.Enroll_Sami_KBS, AIU.enrolledIn,       AIU.KnowledgeBasedSystems))
g.add((AIU.Enroll_Sami_KBS, AIU.hasGrade,         Literal("B-")))

g.add((AIU.Enroll_Sami_MM,  RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Sami_MM,  AIU.enrolledStudent,  AIU.Sami))
g.add((AIU.Enroll_Sami_MM,  AIU.enrolledIn,       AIU.MultimediaSystems))
g.add((AIU.Enroll_Sami_MM,  AIU.hasGrade,         Literal("C")))

# ── Omar ──
g.add((AIU.Omar, RDF.type,               AIU.Student))
g.add((AIU.Omar, AIU.belongsToDepartment, AIU.Network_Department))
g.add((AIU.Omar, AIU.hasEmail,            Literal("omar@student.example.edu")))
g.add((AIU.Omar, AIU.supervisedBy,        AIU.Dr_Ahmad))

g.add((AIU.Enroll_Omar_CN, RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Omar_CN, AIU.enrolledStudent,  AIU.Omar))
g.add((AIU.Enroll_Omar_CN, AIU.enrolledIn,       AIU.ComputerNetworks))
g.add((AIU.Enroll_Omar_CN, AIU.hasGrade,         Literal("A-")))

g.add((AIU.Enroll_Omar_DB, RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Omar_DB, AIU.enrolledStudent,  AIU.Omar))
g.add((AIU.Enroll_Omar_DB, AIU.enrolledIn,       AIU.DatabaseSystems))
g.add((AIU.Enroll_Omar_DB, AIU.hasGrade,         Literal("C")))

# ── Lina ──
g.add((AIU.Lina, RDF.type,               AIU.Student))
g.add((AIU.Lina, AIU.belongsToDepartment, AIU.SW_Department))
g.add((AIU.Lina, AIU.hasEmail,            Literal("lina@student.example.edu")))
g.add((AIU.Lina, AIU.supervisedBy,        AIU.Dr_Raoof))

g.add((AIU.Enroll_Lina_MM, RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Lina_MM, AIU.enrolledStudent,  AIU.Lina))
g.add((AIU.Enroll_Lina_MM, AIU.enrolledIn,       AIU.MultimediaSystems))
g.add((AIU.Enroll_Lina_MM, AIU.hasGrade,         Literal("B")))

# ── Khalid ──
g.add((AIU.Khalid, RDF.type,               AIU.Student))
g.add((AIU.Khalid, AIU.belongsToDepartment, AIU.AI_Department))
g.add((AIU.Khalid, AIU.hasEmail,            Literal("khalid@student.example.edu")))
g.add((AIU.Khalid, AIU.supervisedBy,        AIU.Dr_Raghad))

g.add((AIU.Enroll_Khalid_ES, RDF.type,            AIU.Enrollment))
g.add((AIU.Enroll_Khalid_ES, AIU.enrolledStudent,  AIU.Khalid))
g.add((AIU.Enroll_Khalid_ES, AIU.enrolledIn,       AIU.ExpertSystems))
g.add((AIU.Enroll_Khalid_ES, AIU.hasGrade,         Literal("C+")))
