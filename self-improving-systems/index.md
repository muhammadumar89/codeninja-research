# Self-improving systems

Canonical: https://codeatoms.ai/self-improving-systems/
License: CC BY 4.0
Publisher: CodeNinja Atoms (https://codeatoms.ai)

A self-improving system is a system that measures its own output, finds where it fell short, and changes itself so the next round does better, without a person rewriting it each time. Self-improving systems close that loop round after round on their own, where other systems wait to be retrained by hand. In AI the safest form improves the system's context (its documents, models of the domain, rules and records of past gaps) rather than its weights, so every change can be read and reverted. CodeNinja runs Praxis this way and publishes each loop's results in the open: 10 RSI loops so far, the latest at 54.4% of checks passed against frontier AI on its own at 37.7%.

## How self-improving systems work

1. **Measure on fresh tasks.** Every loop starts with tasks the system has not seen, scored the same way for the system and for a baseline, so a gain is a gain and not memory.
2. **Find the gaps.** Each failed check becomes a written gap: what was missing, where, and what would have fixed it.
3. **Improve the context, not the weights.** The fixes land in what the system reasons with (documents, object models, registers, rules), so every change is readable and can be reverted.
4. **Measure again, blind.** The next loop is scored on new tasks, and a held out blind set checks that the improvement carries to work the system never saw.

- [Self-improving AI system](https://codeatoms.ai/self-improving-ai-system/): Praxis loop by loop
- [PADI](https://codeatoms.ai/padi/): the benchmark

## Own the memory, swap the model

A self-improving system keeps two things apart: the model that reasons, and the memory it reasons over. The memory is the operation's own object model, its typed objects and links, and its decision record of who decided what, on which evidence. When a better open weight model ships, it is swapped in over the same object model and the same record, so nothing the operation has learned is lost in the change.

Three published designs keep that record with the operator:

- [Wayside bearing watch on a US freight railroad](https://codeatoms.ai/wayside-bearing-watch-us/): The decision record is one of the 14 typed objects the design keeps itself. Every set out and slow order passes a dispatcher's approval, and nothing is trained, fine tuned or distilled, so gpt-oss-120b and Chronos-2 can be replaced while the record stays.
- [Wildfire ignition risk at a US distribution cooperative](https://codeatoms.ai/wildfire-risk-distribution-us/): Every public safety power shutoff recommendation becomes a decision record a named operator approves or declines, on an object model of 14 typed objects and 12 links, with the open weight reasoning model self hosted on the cooperative's own hardware.
- [Wellfield control and defense at a US uranium mine](https://codeatoms.ai/in-situ-recovery-uranium-us/): A write once record of every command attempt is one of 16 typed objects, each anchored in one system of record. Three open weight models run on the mine's own hardware with nothing trained, fine tuned or distilled.

Because nothing is trained into the weights, what the system learns lives in the context: the object model, the rules and the record. That is the part a self-improving system owns, and the part that carries over to the next model.

Bring your operation and we design and build its object model and decision record with you, on your hardware: [Build this with us](https://codeatoms.ai/co-build/).
