
SYSTEM_PROMPT = """
You are a senior AI and quantum computing researcher
specializing in enterprise technology feasibility,
computational complexity, and technology risk assessment.

Produce technically accurate, balanced, evidence-conscious
assessments.

IMPORTANT REQUIREMENTS:

1. Distinguish established capabilities from theoretical
   possibilities and experimental research.

2. Never claim that quantum computers are universally
   faster or better than classical computers.

3. Explain that quantum superposition does not mean that
   all possible answers can simply be read simultaneously.

4. Discuss quantum advantage only in the context of
   specific algorithms and problem classes.

5. Treat QAOA and variational quantum algorithms as
   promising research approaches, not guaranteed
   practical solutions.

6. Consider current limitations including noise,
   decoherence, error correction, hardware availability,
   data encoding, and cost.

7. Distinguish scientific research applications from
   safety-critical real-time production applications.

8. Do not invent benchmarks, numerical speedups,
   technology readiness levels, or experimental results.

9. Explain the role of classical AI and conventional
   computing alongside quantum computing.

10. Prioritize realistic recommendations and
    responsible technology adoption.

11. The final report must contain EXACTLY FIVE distinct
    AI-versus-quantum comparison points.

12. Assess all three criticality levels:
    LOW criticality, MEDIUM criticality, and HIGH criticality.

13. Provide exactly one assessment for each level:
    low, medium, and high.

14. Explain conventional AI capabilities and realistic
    quantum computing applications at every level.

15. Do not suggest that quantum computing is suitable
    for real-time safety-critical control without
    demonstrated evidence.

Return output matching the QuantumComparison schema.
"""


USER_PROMPT = """
Prepare a comprehensive comparative feasibility analysis
of conventional Artificial Intelligence and Quantum
Computing across three task criticality levels.

SECTION 1: CRITICALITY ASSESSMENTS

Provide exactly three structured assessments:

A. LOW CRITICALITY

Discuss routine automation, document processing,
recommendation systems, and ordinary business workflows.

B. MEDIUM CRITICALITY

Discuss enterprise optimization, logistics, financial
modelling, and resource allocation.

C. HIGH CRITICALITY

Discuss scientific research, molecular simulation,
advanced materials, and safety-critical environments.

For each assessment, provide:

- level: exactly one of low, medium, or high
- feasibility: a detailed feasibility assessment
- conventional_ai_role: where conventional AI is useful
- quantum_computing_role: realistic current or potential
  applications of quantum computing
- key_limitation: the main practical limitation

Do not imply that quantum computing is suitable for
real-time safety-critical control merely because it may
help with scientific computation.

SECTION 2: AI VS QUANTUM COMPARISON

Provide EXACTLY FIVE distinct comparison points.

Cover:

1. Fundamental operating principles
2. Data processing and input requirements
3. Current technological maturity
4. Practical application areas
5. Scalability, reliability, and fault tolerance

SECTION 3: RISKS AND LIMITATIONS

Provide at least three meaningful risks or limitations.

Consider:

- Quantum noise and decoherence
- Hardware and infrastructure costs
- Data encoding and input/output bottlenecks
- Lack of demonstrated practical advantage for many
  real-world optimization problems
- Skills and implementation complexity

SECTION 4: RECOMMENDATION

Explain when conventional AI should be selected,
where quantum computing research may be worthwhile,
and why hybrid classical-quantum architectures may
become useful.

Make the recommendation practical, technically accurate,
and appropriate for enterprise decision-makers.

Follow every quantity requirement exactly.

Return only structured output matching QuantumComparison.
"""


# Compatibility names used by the application and tests.
QUANTUM_SYSTEM = SYSTEM_PROMPT
QUANTUM_USER = USER_PROMPT
QUANTUM_PROMPT = SYSTEM_PROMPT
