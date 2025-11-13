# Understanding Graphviz as a DSL

The key insight about using Graphviz for documentation.

## Traditional Documentation Problems

> Documentation becomes a "wall of text" that's hard to navigate and maintain

### Common Issues

- Hard to find specific information
- Difficult to see relationships
- Gets out of date quickly
- Not machine-readable

## The Graphviz Enlightenment

### Initial Approach: Pretty Diagrams

Started with trying to create beautiful flowcharts:

- Overwhelming with too many nodes
- Lost the important details
- Hard to maintain

### Failed Iteration: Oversimplification

Then tried simplifying:

1. Removed too much detail
2. Lost important context
3. Not useful as documentation

### The Real Insight

> Graphviz DOT language is a DSL for executable process definitions

#### What This Means

The text representation itself becomes:
- **Searchable**: Find patterns with grep
- **Structured**: Enforces clear thinking
- **Executable**: Can be processed by tools and AI
- **Evolutionary**: Version control shows changes

#### Key Benefits

```python
# The DOT file itself is the documentation
# Not just a pretty picture
digraph process {
  A -> B [label="transform"];
  B -> C [label="validate"];
}
```

## Living Documentation

### Version Controlled

- Track changes over time
- See how processes evolve
- Understand decision history

### Machine Readable

> AI and tools can parse and understand the structure

- Claude can read and follow the process
- Tools can validate workflows
- Automated analysis possible

### Human Friendly

1. Visual when you need it
2. Textual when searching
3. Structured for clarity

## Practical Applications

### Process Documentation

Document workflows as executable definitions:

- Onboarding processes
- Development workflows
- Deployment procedures
- Incident response

### Knowledge Mapping

Map relationships between concepts:

- Architecture decisions
- System dependencies
- Team responsibilities

### Project Planning

> Living plans that evolve with the project

Track project structure:
1. Milestones
2. Dependencies
3. Deliverables
4. Resources

## The Philosophy

This isn't about making pretty diagrams.

It's about creating **structured, searchable, executable process definitions** that happen to also render nicely when visualized.

Every time you learn something new, it becomes a new node or edge in the living documentation.

## Resources

- [Original Blog Post](https://blog.fsck.com/2025/09/29/using-graphviz-for-claudemd/)
- [Graphviz Documentation](https://graphviz.org)
- [DOT Language Guide](https://graphviz.org/doc/info/lang.html)
