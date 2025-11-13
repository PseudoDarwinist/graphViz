#!/usr/bin/env python3
"""
Markdown to Graphviz Converter

Converts markdown files into Graphviz graphs with color-coded shapes.
Inspired by the insight that Graphviz DOT is a DSL for executable process definitions.
"""

import argparse
import re
import sys
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import mistune


class GraphNode:
    """Represents a node in the graph"""

    def __init__(self, node_id: str, label: str, shape: str, color: str,
                 fillcolor: str, style: str = "filled"):
        self.node_id = node_id
        self.label = label
        self.shape = shape
        self.color = color
        self.fillcolor = fillcolor
        self.style = style

    def to_dot(self) -> str:
        """Convert node to DOT format"""
        # Escape quotes and newlines in label
        escaped_label = self.label.replace('"', '\\"').replace('\n', '\\n')
        return (f'  {self.node_id} [label="{escaped_label}", '
                f'shape={self.shape}, color="{self.color}", '
                f'fillcolor="{self.fillcolor}", style="{self.style}"];')


class GraphEdge:
    """Represents an edge in the graph"""

    def __init__(self, from_id: str, to_id: str, label: str = "", style: str = "solid"):
        self.from_id = from_id
        self.to_id = to_id
        self.label = label
        self.style = style

    def to_dot(self) -> str:
        """Convert edge to DOT format"""
        if self.label:
            escaped_label = self.label.replace('"', '\\"')
            return f'  {self.from_id} -> {self.to_id} [label="{escaped_label}", style={self.style}];'
        return f'  {self.from_id} -> {self.to_id} [style={self.style}];'


class MarkdownGraphRenderer(mistune.HTMLRenderer):
    """Custom renderer that builds a graph structure from markdown"""

    # Color scheme for different element types
    COLORS = {
        'heading1': ('#1a237e', '#3f51b5'),  # Dark blue, lighter blue
        'heading2': ('#283593', '#5c6bc0'),
        'heading3': ('#303f9f', '#7986cb'),
        'heading4': ('#3949ab', '#9fa8da'),
        'heading5': ('#3d5afe', '#c5cae9'),
        'heading6': ('#536dfe', '#e8eaf6'),
        'list': ('#1b5e20', '#66bb6a'),      # Dark green, light green
        'list_item': ('#2e7d32', '#81c784'),
        'code_block': ('#f57f17', '#fff59d'), # Dark yellow, light yellow
        'inline_code': ('#f9a825', '#fff9c4'),
        'link': ('#4a148c', '#ba68c8'),      # Dark purple, light purple
        'blockquote': ('#e65100', '#ffb74d'), # Dark orange, light orange
        'paragraph': ('#424242', '#e0e0e0'), # Dark gray, light gray
        'emphasis': ('#d32f2f', '#ef9a9a'),  # Red
        'table': ('#006064', '#80deea'),     # Teal
    }

    def __init__(self):
        super().__init__()
        self.nodes: List[GraphNode] = []
        self.edges: List[GraphEdge] = []
        self.node_counter = 0
        self.current_heading = None
        self.last_node = None
        self.heading_stack: List[Tuple[int, str]] = []  # (level, node_id)

    def _create_node_id(self) -> str:
        """Generate a unique node ID"""
        self.node_counter += 1
        return f"node_{self.node_counter}"

    def _add_node(self, label: str, node_type: str, shape: str = "box") -> str:
        """Add a node to the graph and return its ID"""
        node_id = self._create_node_id()
        color, fillcolor = self.COLORS.get(node_type, ('#000000', '#ffffff'))

        # Truncate long labels for readability
        display_label = label[:100] + "..." if len(label) > 100 else label

        node = GraphNode(node_id, display_label, shape, color, fillcolor)
        self.nodes.append(node)

        # Connect to previous node (flow)
        if self.last_node:
            edge = GraphEdge(self.last_node, node_id, style="solid")
            self.edges.append(edge)

        self.last_node = node_id
        return node_id

    def _add_edge(self, from_id: str, to_id: str, label: str = "", style: str = "solid"):
        """Add an edge between nodes"""
        edge = GraphEdge(from_id, to_id, label, style)
        self.edges.append(edge)

    def heading(self, text: str, level: int, **attrs) -> str:
        """Render heading"""
        node_type = f'heading{level}'
        shape = "box" if level <= 2 else "ellipse"
        node_id = self._add_node(f"{'#' * level} {text}", node_type, shape)

        # Update heading hierarchy
        # Remove deeper headings from stack
        self.heading_stack = [(l, nid) for l, nid in self.heading_stack if l < level]

        # Connect to parent heading if exists
        if self.heading_stack:
            parent_level, parent_id = self.heading_stack[-1]
            # Add hierarchical edge (dashed to distinguish from flow)
            self._add_edge(parent_id, node_id, "", "dashed")

        self.heading_stack.append((level, node_id))
        self.current_heading = node_id

        return ""

    def paragraph(self, text: str) -> str:
        """Render paragraph"""
        if text.strip():
            self._add_node(text.strip(), 'paragraph', 'box')
        return ""

    def list(self, text: str, ordered: bool, **attrs) -> str:
        """Render list"""
        list_type = "Ordered List" if ordered else "Unordered List"
        self._add_node(list_type, 'list', 'folder')
        return ""

    def list_item(self, text: str, **attrs) -> str:
        """Render list item"""
        # Clean up text
        clean_text = re.sub(r'<[^>]+>', '', text).strip()
        if clean_text:
            self._add_node(f"• {clean_text}", 'list_item', 'note')
        return ""

    def block_code(self, code: str, info: Optional[str] = None) -> str:
        """Render code block"""
        lang = info if info else "code"
        label = f"[{lang}]\\n{code[:80]}..." if len(code) > 80 else f"[{lang}]\\n{code}"
        self._add_node(label, 'code_block', 'component')
        return ""

    def block_quote(self, text: str) -> str:
        """Render blockquote"""
        clean_text = re.sub(r'<[^>]+>', '', text).strip()
        self._add_node(f'"{clean_text}"', 'blockquote', 'diamond')
        return ""

    def link(self, text: str, url: str, title: Optional[str] = None, **attrs) -> str:
        """Render link"""
        label = text if text else url
        node_id = self._add_node(f"🔗 {label}", 'link', 'oval')

        # If it's an internal link (anchor), we could potentially connect it
        # For now, just show the link as a node
        return ""

    def emphasis(self, text: str) -> str:
        """Render emphasis (italic)"""
        return f"<i>{text}</i>"

    def strong(self, text: str) -> str:
        """Render strong (bold)"""
        return f"<b>{text}</b>"

    def codespan(self, text: str) -> str:
        """Render inline code"""
        return f"`{text}`"

    def image(self, src: str, alt: str = "", title: Optional[str] = None) -> str:
        """Render image"""
        label = f"Image: {alt if alt else src}"
        self._add_node(label, 'link', 'hexagon')
        return ""


class MarkdownToGraphviz:
    """Main converter class"""

    def __init__(self, verbose: bool = False):
        self.verbose = verbose
        self.renderer = MarkdownGraphRenderer()
        self.markdown = mistune.Markdown(renderer=self.renderer)

    def parse_markdown(self, content: str):
        """Parse markdown content and build graph"""
        if self.verbose:
            print("Parsing markdown content...")

        # Parse the markdown
        self.markdown(content)

        if self.verbose:
            print(f"Created {len(self.renderer.nodes)} nodes and {len(self.renderer.edges)} edges")

    def generate_dot(self) -> str:
        """Generate DOT format output"""
        lines = [
            'digraph markdown {',
            '  # Graph attributes',
            '  rankdir=TB;  # Top to bottom layout',
            '  node [fontname="Arial", fontsize=10];',
            '  edge [fontname="Arial", fontsize=8];',
            '  graph [splines=ortho, nodesep=0.5, ranksep=0.8];',
            '  bgcolor="white";',
            '',
            '  # Nodes',
        ]

        # Add all nodes
        for node in self.renderer.nodes:
            lines.append(node.to_dot())

        lines.append('')
        lines.append('  # Edges')

        # Add all edges
        for edge in self.renderer.edges:
            lines.append(edge.to_dot())

        lines.append('}')

        return '\n'.join(lines)

    def save_dot(self, output_path: str):
        """Save DOT file"""
        dot_content = self.generate_dot()

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(dot_content)

        if self.verbose:
            print(f"DOT file saved to: {output_path}")

    def render_graph(self, dot_path: str, output_path: str, format: str = 'png'):
        """Render graph using Graphviz"""
        try:
            import subprocess

            if self.verbose:
                print(f"Rendering graph to {format} format...")

            cmd = ['dot', f'-T{format}', dot_path, '-o', output_path]
            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode != 0:
                print(f"Error rendering graph: {result.stderr}", file=sys.stderr)
                return False

            if self.verbose:
                print(f"Graph rendered to: {output_path}")

            return True

        except FileNotFoundError:
            print("Error: Graphviz 'dot' command not found. Please install Graphviz.",
                  file=sys.stderr)
            return False
        except Exception as e:
            print(f"Error rendering graph: {e}", file=sys.stderr)
            return False


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Convert Markdown files to Graphviz graphs with color-coded shapes',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python md_to_graphviz.py input.md
  python md_to_graphviz.py input.md -o output.png
  python md_to_graphviz.py input.md -o diagram.svg -f svg
  python md_to_graphviz.py input.md --no-render --verbose
        """
    )

    parser.add_argument('input', help='Input markdown file')
    parser.add_argument('-o', '--output', help='Output file path (default: output.dot)')
    parser.add_argument('-f', '--format',
                       choices=['dot', 'png', 'svg', 'pdf'],
                       default='dot',
                       help='Output format (default: dot)')
    parser.add_argument('--no-render', action='store_true',
                       help='Only generate DOT file, do not render')
    parser.add_argument('--verbose', action='store_true',
                       help='Show detailed processing information')

    args = parser.parse_args()

    # Read input file
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {args.input}", file=sys.stderr)
        return 1

    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"Error reading input file: {e}", file=sys.stderr)
        return 1

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        if args.format == 'dot':
            output_path = 'output.dot'
        else:
            output_path = f'output.{args.format}'

    # Create converter
    converter = MarkdownToGraphviz(verbose=args.verbose)

    # Parse markdown
    converter.parse_markdown(content)

    # Generate DOT file
    dot_path = output_path if args.format == 'dot' else 'temp.dot'
    converter.save_dot(dot_path)

    # Render if requested
    if not args.no_render and args.format != 'dot':
        success = converter.render_graph(dot_path, output_path, args.format)

        # Clean up temp file
        if dot_path != output_path:
            Path(dot_path).unlink(missing_ok=True)

        if not success:
            return 1

    print(f"✓ Successfully converted {args.input} to {output_path}")
    return 0


if __name__ == '__main__':
    sys.exit(main())
