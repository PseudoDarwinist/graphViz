#!/bin/bash
# Test script to verify the markdown to graphviz converter

echo "Testing Markdown to Graphviz Converter"
echo "======================================="
echo ""

# Test 1: Simple example
echo "Test 1: Simple example..."
python md_to_graphviz.py examples/simple_example.md -o examples/simple_example.dot
if [ $? -eq 0 ]; then
    echo "✓ Simple example converted successfully"
else
    echo "✗ Simple example failed"
    exit 1
fi
echo ""

# Test 2: Process workflow
echo "Test 2: Process workflow..."
python md_to_graphviz.py examples/process_workflow.md -o examples/process_workflow.dot --verbose
if [ $? -eq 0 ]; then
    echo "✓ Process workflow converted successfully"
else
    echo "✗ Process workflow failed"
    exit 1
fi
echo ""

# Test 3: Knowledge graph
echo "Test 3: Knowledge graph..."
python md_to_graphviz.py examples/knowledge_graph.md -o examples/knowledge_graph.dot
if [ $? -eq 0 ]; then
    echo "✓ Knowledge graph converted successfully"
else
    echo "✗ Knowledge graph failed"
    exit 1
fi
echo ""

echo "======================================="
echo "All tests passed! ✓"
echo ""
echo "Generated DOT files:"
ls -lh examples/*.dot test_output.dot 2>/dev/null || true
echo ""
echo "To visualize the graphs (if Graphviz is installed):"
echo "  dot -Tpng examples/simple_example.dot -o examples/simple_example.png"
echo "  dot -Tsvg examples/process_workflow.dot -o examples/process_workflow.svg"
echo "  dot -Tpdf examples/knowledge_graph.dot -o examples/knowledge_graph.pdf"
