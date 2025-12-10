# -*- coding: utf-8 -*-
from lark import Lark, Tree
import graphviz

# Load grammar from file
with open("grammar.lark", "r") as f:
    grammar_text = f.read()

# Create parsers for both LMD and RMD
parser_lmd = Lark(grammar_text, start='start', parser='lalr')  # LALR for LMD
parser_rmd = Lark(grammar_text, start='start', parser='earley')  # Earley for RMD

def parse_code(code, mode='both'):
    """Parse the input code and return parse trees"""
    try:
        # Clean up input
        code = code.strip()
        result = {}

        # Generate LMD parse tree
        if mode in ['lmd', 'both']:
            try:
                tree_lmd = parser_lmd.parse(code)
                if isinstance(tree_lmd, Tree):
                    # Convert operator tokens to appropriate node types
                    result['lmd'] = preprocess_tree(tree_lmd)
                else:
                    raise ValueError("Invalid parse tree structure for LMD")
            except Exception as e:
                raise ValueError(f"LMD parsing error: {str(e)}")

        # Generate RMD parse tree
        if mode in ['rmd', 'both']:
            try:
                tree_rmd = parser_rmd.parse(code)
                if isinstance(tree_rmd, Tree):
                    # Convert operator tokens to appropriate node types
                    result['rmd'] = preprocess_tree(tree_rmd)
                else:
                    raise ValueError("Invalid parse tree structure for RMD")
            except Exception as e:
                raise ValueError(f"RMD parsing error: {str(e)}")

        return result
    except Exception as e:
        return str(e)

def preprocess_tree(tree):
    """Process the parse tree to ensure proper node types"""
    if not isinstance(tree, Tree):
        return tree
        
    # Process children first
    new_children = [preprocess_tree(child) for child in tree.children]
    
    # Handle specific node types
    if tree.data == 'add':
        # Ensure we have exactly two operands for addition
        if len(new_children) != 2:
            new_children = [new_children[0], Tree('number', [new_children[-1]])]
    elif tree.data == 'mul':
        # Ensure we have exactly two operands for multiplication
        if len(new_children) != 2:
            new_children = [new_children[0], Tree('number', [new_children[-1]])]
            
    # Create new tree with processed children
    return Tree(tree.data, new_children)

def tree_to_graphviz(tree):
    dot = graphviz.Digraph(format='png')
    
    def clean_label(label):
        """Clean the label for display"""
        label = str(label)
        if label in ['+', '*', '(', ')']:
            return f'"{label}"'
        return label

    def add_nodes_edges(node, parent=None):
        node_id = str(id(node))
        if isinstance(node, Tree):
            label = node.data
            if label == 'start':
                label = 'ROOT'
            elif label == 'add':
                label = '+'
            elif label == 'mul':
                label = '*'
        else:
            label = clean_label(node)
        dot.node(node_id, label)
        if parent:
            dot.edge(parent, node_id)
        if isinstance(node, Tree):
            for child in node.children:
                add_nodes_edges(child, node_id)

    add_nodes_edges(tree)
    return dot

def _tree_to_string(tree):
    if isinstance(tree, Tree):
        return f"{tree.data} ({' '.join(_tree_to_string(child) for child in tree.children)})"
    return str(tree)

def get_lmd_steps(tree):
    """Generate Left-Most Derivation steps with proper sentential forms"""
    steps = ["expr"]  # Start with the start symbol
    
    def find_leftmost_nonterminal(form_parts):
        """Find the index of the leftmost non-terminal in the sentential form"""
        nonterminals = ['expr', 'term', 'factor']
        for i, part in enumerate(form_parts):
            if part in nonterminals:
                return i
        return -1
    
    def expand_node(node, form_parts, position):
        """Recursively expand nodes in leftmost order"""
        if not isinstance(node, Tree):
            return
        
        # Map node type to non-terminal
        if node.data == 'start':
            # Start: expr
            form_parts[position] = 'expr' if len(node.children) > 0 else str(node.children[0])
            if node.children:
                expand_node(node.children[0], form_parts, position)
                
        elif node.data == 'single':
            # expr → term
            form_parts[position] = 'term'
            steps.append(' '.join(form_parts))
            if node.children:
                expand_node(node.children[0], form_parts, position)
                
        elif node.data == 'add':
            # expr → expr + term
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['expr', '+', 'term'] + right_part)
            steps.append(' '.join(form_parts))
            
            # Expand left expr first (LMD)
            expand_node(node.children[0], form_parts, position)
            # Then find and expand term
            term_pos = find_leftmost_nonterminal(form_parts)
            if term_pos >= 0:
                expand_node(node.children[1], form_parts, term_pos)
                
        elif node.data == 'sub':
            # expr → expr - term
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['expr', '-', 'term'] + right_part)
            steps.append(' '.join(form_parts))
            
            expand_node(node.children[0], form_parts, position)
            term_pos = find_leftmost_nonterminal(form_parts)
            if term_pos >= 0:
                expand_node(node.children[1], form_parts, term_pos)
                
        elif node.data == 'single_factor':
            # term → factor
            form_parts[position] = 'factor'
            steps.append(' '.join(form_parts))
            if node.children:
                expand_node(node.children[0], form_parts, position)
                
        elif node.data == 'mul':
            # term → term * factor
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['term', '*', 'factor'] + right_part)
            steps.append(' '.join(form_parts))
            
            # Expand left term first (LMD)
            expand_node(node.children[0], form_parts, position)
            # Then find and expand factor
            factor_pos = find_leftmost_nonterminal(form_parts)
            if factor_pos >= 0:
                expand_node(node.children[1], form_parts, factor_pos)
                
        elif node.data == 'paren':
            # factor → ( expr )
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['(', 'expr', ')'] + right_part)
            steps.append(' '.join(form_parts))
            
            # Find expr position
            expr_pos = find_leftmost_nonterminal(form_parts)
            if expr_pos >= 0:
                expand_node(node.children[0], form_parts, expr_pos)
                
        elif node.data == 'var':
            # factor → NAME
            form_parts[position] = str(node.children[0])
            steps.append(' '.join(form_parts))
            
        elif node.data == 'number':
            # factor → NUMBER
            form_parts[position] = str(node.children[0])
            steps.append(' '.join(form_parts))
    
    form = ['expr']
    expand_node(tree, form, 0)
    return steps

def get_rmd_steps(tree):
    """Generate Right-Most Derivation steps with proper sentential forms"""
    steps = ["expr"]  # Start with the start symbol
    
    def find_rightmost_nonterminal(form_parts):
        """Find the index of the rightmost non-terminal in the sentential form"""
        nonterminals = ['expr', 'term', 'factor']
        for i in range(len(form_parts) - 1, -1, -1):
            if form_parts[i] in nonterminals:
                return i
        return -1
    
    def expand_node(node, form_parts, position):
        """Recursively expand nodes in rightmost order"""
        if not isinstance(node, Tree):
            return
        
        # Map node type to non-terminal
        if node.data == 'start':
            # Start: expr
            form_parts[position] = 'expr' if len(node.children) > 0 else str(node.children[0])
            if node.children:
                expand_node(node.children[0], form_parts, position)
                
        elif node.data == 'single':
            # expr → term
            form_parts[position] = 'term'
            steps.append(' '.join(form_parts))
            if node.children:
                expand_node(node.children[0], form_parts, position)
                
        elif node.data == 'add':
            # expr → expr + term
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['expr', '+', 'term'] + right_part)
            steps.append(' '.join(form_parts))
            
            # Expand right term first (RMD)
            term_pos = find_rightmost_nonterminal(form_parts)
            if term_pos >= 0:
                expand_node(node.children[1], form_parts, term_pos)
            # Then expand left expr
            expr_pos = find_rightmost_nonterminal(form_parts)
            if expr_pos >= 0:
                expand_node(node.children[0], form_parts, expr_pos)
                
        elif node.data == 'sub':
            # expr → expr - term
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['expr', '-', 'term'] + right_part)
            steps.append(' '.join(form_parts))
            
            term_pos = find_rightmost_nonterminal(form_parts)
            if term_pos >= 0:
                expand_node(node.children[1], form_parts, term_pos)
            expr_pos = find_rightmost_nonterminal(form_parts)
            if expr_pos >= 0:
                expand_node(node.children[0], form_parts, expr_pos)
                
        elif node.data == 'single_factor':
            # term → factor
            form_parts[position] = 'factor'
            steps.append(' '.join(form_parts))
            if node.children:
                expand_node(node.children[0], form_parts, position)
                
        elif node.data == 'mul':
            # term → term * factor
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['term', '*', 'factor'] + right_part)
            steps.append(' '.join(form_parts))
            
            # Expand right factor first (RMD)
            factor_pos = find_rightmost_nonterminal(form_parts)
            if factor_pos >= 0:
                expand_node(node.children[1], form_parts, factor_pos)
            # Then expand left term
            term_pos = find_rightmost_nonterminal(form_parts)
            if term_pos >= 0:
                expand_node(node.children[0], form_parts, term_pos)
                
        elif node.data == 'paren':
            # factor → ( expr )
            left_part = form_parts[:position]
            right_part = form_parts[position+1:]
            form_parts.clear()
            form_parts.extend(left_part + ['(', 'expr', ')'] + right_part)
            steps.append(' '.join(form_parts))
            
            # Find expr position
            expr_pos = find_rightmost_nonterminal(form_parts)
            if expr_pos >= 0:
                expand_node(node.children[0], form_parts, expr_pos)
                
        elif node.data == 'var':
            # factor → NAME
            form_parts[position] = str(node.children[0])
            steps.append(' '.join(form_parts))
            
        elif node.data == 'number':
            # factor → NUMBER
            form_parts[position] = str(node.children[0])
            steps.append(' '.join(form_parts))
    
    form = ['expr']
    expand_node(tree, form, 0)
    return steps
