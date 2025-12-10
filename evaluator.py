from lark import Tree

class ExpressionEvaluator:
    def __init__(self):
        self.variables = {}
        self.steps = []
        
    def clear(self):
        self.variables.clear()
        self.steps = []
        
    def set_variable(self, name, value):
        self.variables[name] = value
    
    def evaluate(self, tree):
        self.steps = []
        try:
            result = self._evaluate_inner(tree.children[0] if tree.data == 'start' else tree)
            return result, self.steps
        except Exception as e:
            raise ValueError(f"Evaluation error: {str(e)}")

    def _evaluate_inner(self, node):
        if not isinstance(node, Tree):
            value = str(node).strip()
            try:
                return float(value)
            except ValueError:
                if value in self.variables:
                    return float(self.variables[value])
                raise ValueError(f"Variable '{value}' not defined")

        if node.data == 'mul':
            left = node.children[0]
            right = node.children[1]
            left_val = self._evaluate_inner(left)
            right_val = self._evaluate_inner(right)
            result = left_val * right_val
            self.steps.append(f"Multiplication: {left_val} * {right_val} = {result}")
            return result

        elif node.data == 'add':
            left_val = self._evaluate_inner(node.children[0])
            right_val = self._evaluate_inner(node.children[1])
            result = left_val + right_val
            self.steps.append(f"Addition: {left_val} + {right_val} = {result}")
            return result
        
        elif node.data == 'sub':
            left_val = self._evaluate_inner(node.children[0])
            right_val = self._evaluate_inner(node.children[1])
            result = left_val - right_val
            self.steps.append(f"Subtraction: {left_val} - {right_val} = {result}")
            return result

        elif node.data in ['expr', 'term', 'factor']:
            return self._evaluate_inner(node.children[0])
        
        elif node.data == 'single':
            return self._evaluate_inner(node.children[0])
        
        elif node.data == 'single_factor':
            return self._evaluate_inner(node.children[0])
        
        elif node.data == 'paren':
            return self._evaluate_inner(node.children[0])
        
        elif node.data == 'number':
            return float(str(node.children[0]))
        
        elif node.data == 'var':
            var_name = str(node.children[0])
            if var_name in self.variables:
                return float(self.variables[var_name])
            raise ValueError(f"Variable '{var_name}' not defined")
        
        elif node.data == 'neg':
            val = self._evaluate_inner(node.children[0])
            return -val
            
        else:
            raise ValueError(f"Unknown operation: {node.data}")

    def validate_tree(self, tree):
        undefined_vars = set()
        
        def check_vars(node):
            if isinstance(node, Tree):
                for child in node.children:
                    check_vars(child)
            else:
                var_name = str(node)
                if var_name.isalpha() and var_name not in self.variables:
                    undefined_vars.add(var_name)
        
        check_vars(tree)
        return list(undefined_vars)
