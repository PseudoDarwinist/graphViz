# Markdown to Graphviz Converter

A powerful tool that converts Markdown files into Graphviz graph visualizations with color-coded shapes.

## The Key Insight

Inspired by [this blog post](https://blog.fsck.com/2025/09/29/using-graphviz-for-claudemd/), this tool embodies a profound realization: **Graphviz's dot language is not just for pretty diagrams - it's a DSL (Domain-Specific Language) for documenting executable, searchable processes.**

The text representation itself becomes structured documentation that can evolve as you discover new patterns. It creates a "living process definition" rather than static documentation.

## Features

- 🎨 **Color-coded shapes** for different markdown elements
  - Headings: Blue boxes (hierarchy preserved)
  - Lists: Green rounded boxes
  - Code blocks: Yellow monospace boxes
  - Links: Purple ovals
  - Blockquotes: Orange diamonds
  - Paragraphs: Light gray boxes

- 📊 **Hierarchical structure** that preserves markdown document flow
- 🔍 **Searchable, structured output** in DOT format
- 🎯 **Executable process definitions** that can be version controlled
- 🚀 **Multiple output formats** (DOT, PNG, SVG, PDF)

## Installation

```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Graphviz (required for rendering)
# On Ubuntu/Debian:
sudo apt-get install graphviz

# On macOS:
brew install graphviz

# On Windows:
# Download from https://graphviz.org/download/
```

## Usage

### Basic Conversion

```bash
# Convert markdown to DOT format
python md_to_graphviz.py input.md

# Generate PNG image
python md_to_graphviz.py input.md -o output.png

# Generate SVG
python md_to_graphviz.py input.md -o output.svg -f svg

# Generate PDF
python md_to_graphviz.py input.md -o output.pdf -f pdf
```

### Options

```bash
python md_to_graphviz.py --help

Options:
  -o, --output    Output file path (default: output.dot)
  -f, --format    Output format: dot, png, svg, pdf (default: dot)
  --no-render     Only generate DOT file, don't render
  --verbose       Show detailed processing information
```

## How It Works

The converter analyzes your markdown file and creates a graph where:

1. **Headings** form the primary structure (with hierarchy)
2. **Content** flows from one element to the next
3. **Links** create explicit connections
4. **Different shapes and colors** make it easy to scan visually

But more importantly, the resulting DOT file is:
- **Searchable**: Find patterns across your documentation
- **Executable**: Can be processed by tools and AI
- **Evolutionary**: Version control shows how your processes change
- **Structured**: Enforces clarity in your thinking

## Examples

See the `examples/` directory for sample markdown files and their generated graphs.

## Philosophy

This tool embraces the insight that Graphviz isn't just about visualization - it's about creating structured, machine-readable process definitions that happen to also be human-readable and pretty when rendered.

Every markdown file can become a living process definition that evolves with your understanding.

## License

MIT License
