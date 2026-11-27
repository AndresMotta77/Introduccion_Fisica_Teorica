# Proyecto 04 — Hidrógeno por tiempo imaginario (original, verbatim)

Source: *Guía 15: proyectos integrales de camino* (course guide, Spanish), section
"Proyecto 04 Hidrógeno por tiempo imaginario", extracted from the .docx the user
supplied on 2026-10-04. Only this project's text and its central reading are
reproduced here; the rest of the guide is not committed. An English translation
follows the original.

---

**Problema a resolver.** ¿Puede extraerse la energía fundamental de $V(r) = - 1/r$ de una representación de integral de camino sin confundir un cálculo ejecutable con una medida probabilística válida? La discretización primitiva a paso finito contiene cerca del origen un factor $\exp(\Delta\tau/r)$, cuya integral radial local diverge.

**Objetivo y magnitudes.** Estimar $E_{1s}$ mediante un tratamiento controlado de la singularidad, comparar con una solución radial independiente e identificar sesgos de paso temporal, longitud de proyección o población. El método se fija en el protocolo: difusión Monte Carlo guiada o una acción efectiva coulombiana, sin exigir implementar ambos.

**Razón física y prueba decisiva.** El límite continuo del problema coulombiano y su discretización primitiva de paso finito tienen comportamientos distintos cerca del origen. El equipo demostrará esta diferencia antes de ejecutar un muestreador. Para el estado $1s$, la comparación radial debe atender a la medida $4\pi r^{2}dr$; graficar una densidad por unidad de volumen como si fuera una probabilidad radial cambiaría la interpretación. En difusión guiada se compararán distintos tamaños de población; en una acción efectiva se comprobará su aproximación a paso corto. No se confundirá una energía compatible con la exacta con una distribución correctamente muestreada.

**Fases con asistencia de IA.**

1. **fase 1:** derivar la representación euclídea y demostrar por qué falla el peso primitivo; solicitar a la IA una revisión de la prueba, comprobarla analíticamente y fijar el estimador de energía.
2. **fase 2:** implementar el método elegido con una función tentativa no exacta y mostrar el caso de control en la primera exposición.
3. **fase 3:** barrer paso temporal y, según la técnica, población o discretización; pedir a otro modelo que identifique fuentes de sesgo y verificar las objeciones con pruebas numéricas.
4. **fase 4:** contrastar energía y distribución radial con el solucionador independiente, y redactar el artículo.

**Punto de llegada y creatividad.** $E_{1s}$ con presupuesto de errores y explicación del origen matemático de la singularidad. Una extensión puede medir $\langle r\rangle$ mediante un estimador puro o explorar el mapeo Duru--Kleinert. Si se usa difusión guiada, un promedio mixto de $r$ no se presentará automáticamente como valor puro. La segunda exposición se dedica a sesgos y comparación independiente. Lectura central: [R4].

**Entregables específicos.** Prueba de la divergencia del peso primitivo, código del método elegido, tabla de sesgos y densidad radial contrastada.

[R4] J. S. Kole y H. De Raedt, «Quantum Monte Carlo Method for Attractive Coulomb Potentials», arXiv:physics/0102015.

---

## Translation

**Problem.** Can the ground-state energy of $V(r)=-1/r$ be extracted from a path-integral representation without confusing an executable calculation with a valid probabilistic measure? The primitive finite-step discretisation contains, near the origin, a factor $\exp(\Delta\tau/r)$ whose local radial integral diverges.

**Objective and quantities.** Estimate $E_{1s}$ through a controlled treatment of the singularity, compare with an independent radial solution, and identify time-step, projection-length or population biases. The method is fixed in the protocol: guided diffusion Monte Carlo or a Coulomb effective action, without requiring both.

**Physical reasoning and decisive test.** The continuum limit of the Coulomb problem and its primitive finite-step discretisation behave differently near the origin. The team will demonstrate this difference before running a sampler. For the $1s$ state, the radial comparison must respect the measure $4\pi r^{2}dr$; plotting a density per unit volume as if it were a radial probability would change the interpretation. In guided diffusion, different population sizes will be compared; with an effective action, its short-step approximation will be checked. An energy compatible with the exact one will not be confused with a correctly sampled distribution.

**Phases with AI assistance.**

1. Phase 1: derive the Euclidean representation and prove why the primitive weight fails; ask the AI to review the proof, check it analytically, and fix the energy estimator.
2. Phase 2: implement the chosen method with an inexact trial function and show the control case in the first presentation.
3. Phase 3: sweep the time step and, depending on the technique, population or discretisation; ask another model to identify sources of bias and verify the objections with numerical tests.
4. Phase 4: compare energy and radial distribution with the independent solver, and write the article.

**End point and creativity.** $E_{1s}$ with an error budget and an explanation of the mathematical origin of the singularity. An extension may measure $\langle r\rangle$ with a pure estimator or explore the Duru–Kleinert mapping. If guided diffusion is used, a mixed average of $r$ will not automatically be presented as a pure value. The second presentation is devoted to biases and independent comparison. Central reading: [R4].

**Specific deliverables.** Proof of the divergence of the primitive weight, code for the chosen method, table of biases, and a checked radial density.
