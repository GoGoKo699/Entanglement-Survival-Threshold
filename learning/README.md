# Learning route

How can an encoded pair stay entangled when two bare qubits fail?

The [30 milestones](milestones.md) follow the [scientific argument](../science/README.md) in two phases.

* **M01–M12** build from one noisy qubit to a test across two laboratories. Twelve questions bring together channel action, measurement and separability.
* **M13–M30** connect individual subsets and error patterns to memory sizes and recovery probabilities. Eighteen questions cover three arguments for universal failure, encoded survival and the cost of useful outcomes.

[Bridge from Watrous](bridge.md) · [Five-qubit example](../science/example.md) · [Exact checks](../verification/README.md) · [Repository](../README.md)

<a name="near-dephasing"></a>

## How many transverse errors can a repetition filter tolerate?

Take transverse error ε = 3δ² as the excess δ above the breaking point tends to zero. Can two physical qubits on each side change whether any entanglement survives?

**Solution.** Yes. One pair is in the annihilating regime because 3 exceeds 2. Two copies per arm put the repetition test on the positive side because 3 is below 4. The test is heralded and says nothing about reliable recovery on every trial.

[Full argument](../science/near-dephasing.md) · [Check the calculation](../verification/check_near_dephasing.py)
