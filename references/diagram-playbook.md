# Diagram Playbook 知识图手册

A knowledge diagram teaches a mechanism. A picture that only looks nice is decoration and does not count.

## Choose the type by the point

- Process or loop: use a flow diagram with nodes and arrows. Use a loop arrow when the process repeats, for example an Agent cycle.

- Two things compared: use a side by side contrast diagram, same steps on both sides, the difference highlighted.

- Parts of a whole: use a layered or exploded diagram, each part labelled with what it does, not only its name.

- Change over time: use a timeline, with the turning point marked.

- Cause and effect: use a chain diagram, one cause per box, no box with two causes.

- ★ System / network layout (v2): use a topology diagram — boxes for machines/services, lines labelled with protocol + port (e.g. RTSP 554, HTTP 80). For implementation chapters this is the default type.

- ★ Command sequence (v2): use a command-chain diagram — each node is one real command in order, arrows labelled with what you should see before running the next one. For Linux/deployment chapters.

## Build rules

- Keep a diagram to 3 to 7 nodes. More nodes means split the point into two chapters.

- Label every arrow with the action that moves along it, for example 看结果, not a bare line.

- Write a caption under every diagram that says what to look at first, in one sentence.

- Render diagrams as inline SVG from the chapter spec so the file works offline and the text stays sharp.

- Use the same words in the diagram as in the text below it. A diagram with different terms from the text creates the confusion it was meant to remove.

## Fail signs

- The diagram could be removed and the chapter loses nothing.

- The caption says 示意图 and nothing more.

- Nodes are nouns only, with no verbs on the arrows.
