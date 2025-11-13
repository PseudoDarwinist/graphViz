# Usage Guide

## Quick Start

### 1. Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install Graphviz
# Ubuntu/Debian:
sudo apt-get install graphviz

# macOS:
brew install graphviz
```

### 2. Basic Usage

Convert a markdown file to DOT format:
```bash
python md_to_graphviz.py examples/simple_example.md
```

This creates `output.dot` by default.

### 3. Generate Image Output

Create a PNG image:
```bash
python md_to_graphviz.py examples/simple_example.md -o diagram.png -f png
```

Create an SVG:
```bash
python md_to_graphviz.py examples/process_workflow.md -o workflow.svg -f svg
```

Create a PDF:
```bash
python md_to_graphviz.py examples/knowledge_graph.md -o knowledge.pdf -f pdf
```

## Advanced Usage

### Verbose Mode

See detailed processing information:
```bash
python md_to_graphviz.py examples/simple_example.md --verbose
```

### Generate DOT Only

Create the DOT file without rendering:
```bash
python md_to_graphviz.py input.md --no-render
```

This is useful if you want to:
- Edit the DOT file manually
- Use a different Graphviz tool
- Process the DOT file with other tools

### Custom Output Path

Specify where to save the output:
```bash
python md_to_graphviz.py input.md -o /path/to/output.png -f png
```

## Understanding the Output

### Color Coding

The converter uses a color-coded scheme:

| Element | Color | Shape |
|---------|-------|-------|
| H1-H2 Headings | Dark Blue | Box |
| H3-H6 Headings | Lighter Blue | Ellipse |
| Lists | Green | Folder/Note |
| Code Blocks | Yellow | Component |
| Links | Purple | Oval |
| Blockquotes | Orange | Diamond |
| Paragraphs | Gray | Box |

### Graph Structure

- **Flow edges** (solid): Show document flow from one element to the next
- **Hierarchy edges** (dashed): Show heading hierarchy relationships
- **Layout**: Top-to-bottom (rankdir=TB)

## Examples

### Example 1: Simple Documentation

```bash
python md_to_graphviz.py examples/simple_example.md -o simple.png -f png
```

This demonstrates basic markdown elements and their visualization.

### Example 2: Process Workflow

```bash
python md_to_graphviz.py examples/process_workflow.md -o workflow.svg -f svg --verbose
```

This shows how to document an executable software development workflow.

### Example 3: Knowledge Graph

```bash
python md_to_graphviz.py examples/knowledge_graph.md -o knowledge.pdf -f pdf
```

This demonstrates the philosophy behind using Graphviz as a DSL.

## Tips

### 1. Keep Markdown Structured

Use proper heading hierarchy (H1 → H2 → H3) for the best results.

### 2. Use Meaningful Headings

Headings become prominent nodes in the graph, so make them descriptive.

### 3. Balance Detail

Too much detail creates cluttered graphs; too little loses meaning. Find the right balance.

### 4. Leverage Blockquotes

Use blockquotes for important insights or notes - they stand out with their diamond shape.

### 5. Code Blocks for Processes

Use code blocks to document concrete steps or commands.

## Integration Ideas

### Version Control

Track your markdown and generated DOT files in git:
```bash
git add my_process.md my_process.dot
git commit -m "Update process definition"
```

### CI/CD Integration

Automatically generate graphs in your CI pipeline:
```bash
# In your CI script
python md_to_graphviz.py docs/process.md -o artifacts/process.svg -f svg
```

### Documentation Site

Generate graphs and include them in your documentation site.

### AI Processing

The structured DOT files can be processed by AI tools like Claude to understand and follow your processes.

## Troubleshooting

### "dot command not found"

Install Graphviz:
- Ubuntu/Debian: `sudo apt-get install graphviz`
- macOS: `brew install graphviz`
- Windows: Download from https://graphviz.org/download/

### Large Graph is Cluttered

- Simplify your markdown
- Break into multiple smaller documents
- Increase image size: `dot -Tpng -Gdpi=300 input.dot -o output.png`

### Unicode Issues

Ensure your markdown file is UTF-8 encoded.

## Philosophy

Remember: This tool embodies the insight that **Graphviz DOT is a DSL for executable process definitions**, not just pretty diagrams.

The DOT file itself is valuable documentation that is:
- Searchable
- Structured
- Machine-readable
- Version-controllable
- Evolutionary

The rendered image is a nice side effect!
