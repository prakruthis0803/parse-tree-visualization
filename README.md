# 🌳 Interactive Parser with LMD/RMD Visualization

A beautiful, interactive multi-page web application that demonstrates **Left-Most Derivation (LMD)** and **Right-Most Derivation (RMD)** for arithmetic expressions. Built with Python, Streamlit, and Lark parser.

![Parser Banner](https://img.shields.io/badge/Parser-Interactive-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.6+-green?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red?style=for-the-badge)

## ✨ Features

### 🏠 Home Page
- Beautiful landing page with gradient design
- Overview of all features
- Quick navigation to different sections
- Interactive feature cards

### 🔍 Parser Page
- 🌲 **Left-Most Derivation (LMD) Visualization** - See how parsers derive expressions from left to right
- 🌳 **Right-Most Derivation (RMD) Visualization** - Understand right-to-left derivation process
- 🧮 **Expression Evaluation** - Automatically evaluate expressions with variables
- 📊 **Parse Tree Metrics** - Analyze tree depth, nodes, operations, and more
- 📥 **Export Options** - Download parse trees as PNG/SVG and analysis reports
- 📋 **Step-by-Step Derivations** - Follow the parsing process in detail
- 🎯 **Sample Expressions** - Quick-start with pre-defined examples

### 📊 Analyzer Page
- Compare multiple expressions side-by-side
- Visual charts and graphs for metrics comparison
- Batch processing capabilities
- Export analysis as CSV
- Rankings and performance comparisons

### 📚 Documentation Page
- Complete usage guide
- Grammar rules and operator precedence
- Detailed examples
- FAQ section
- Tips and best practices

### 🎨 Enhanced UI
- Modern gradient-based design
- Smooth animations and transitions
- Responsive layout for all devices
- Organized tabs for better navigation
- Color-coded sections for clarity

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher
- pip package manager

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/prakruthis0803/TOC.git
   cd TOC
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   streamlit run Home.py
   ```

4. Open your browser and navigate to `http://localhost:8501`

## 📖 How to Use

### Quick Start with Parser Page

#### Step 1: Enter Expression
- Navigate to the 🔍 **Parser** page from the sidebar
- Type your mathematical expression in the left input box
- Or click a sample expression button for quick testing
- Supported operators: `+`, `-`, `*`
- Use parentheses `()` to control order of operations
- Example: `a + b * (c + 2)`

### Step 2: Define Variables
- Enter variable values in the right input box
- One variable per line
- Format: `variable=value`
- Example:
  ```
  a=1
  b=2
  c=3
  ```

### Step 3: Parse!
- Click the **"🚀 Parse Expression"** button
- View the LMD and RMD parse trees
- See step-by-step derivations
- Check evaluation results and metrics

### Step 4: Export (Optional)
- Download parse trees as PNG or SVG
- Save complete analysis report as TXT

## 🎯 Example Expressions

| Expression | Description |
|------------|-------------|
| `a + b` | Simple addition |
| `a + b * c` | Multiplication precedence |
| `(a + b) * c` | Parentheses grouping |
| `a + b * (c + d)` | Complex nested expression |
| `a * b + c * d` | Multiple operations |

## 🛠️ Technical Details

### Grammar Support

The parser supports the following grammar:

```
expr: term | expr "+" term | expr "-" term
term: factor | term "*" factor
factor: NUMBER | NAME | "(" expr ")" | "-" factor
```

### Project Structure

```
.
├── app.py              # Main Streamlit application with UI
├── parser_engine.py    # Core parsing logic using Lark
├── evaluator.py        # Expression evaluation engine
├── metrics.py          # Parse tree metrics calculator
├── grammar.lark        # Lark grammar definition
└── requirements.txt    # Project dependencies
```

## 🎨 UI Features

- **Gradient Background** - Beautiful purple-to-violet gradient
- **Animated Elements** - Smooth transitions and hover effects
- **Color-Coded Sections** - Different gradients for each component
- **Responsive Layout** - Wide layout for better visualization
- **Interactive Sidebar** - Quick access to examples and help
- **Custom Fonts** - Poppins font family for modern look

## 📊 Metrics Provided

- 🌳 **Tree Depth** - Maximum depth of the parse tree
- 📦 **Total Nodes** - Number of nodes in the tree
- ⚙️ **Operations** - Count of arithmetic operations
- 🔤 **Variables** - Number of unique variables
- 🔢 **Numbers** - Count of numeric literals
- ⏱️ **Parsing Time** - Time taken to parse (in milliseconds)

## 🌟 Real-World Applications

This parser demonstrates concepts used in:

- **Programming Language Compilers** (C, Java, Python)
- **Database Query Parsers** (SQL)
- **Mathematical Software** (MATLAB, Mathematica)
- **Web Browsers** (JavaScript engines)
- **Configuration File Parsers** (JSON, YAML)

## 📚 Educational Value

Perfect for:
- Computer Science students learning compiler design
- Understanding operator precedence
- Visualizing parse tree construction
- Learning about LMD vs RMD parsing strategies
- Debugging complex expressions

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests
- Improve documentation

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Prakruthi S**
- GitHub: [@prakruthis0803](https://github.com/prakruthis0803)

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Parser powered by [Lark](https://github.com/lark-parser/lark)
- Visualizations using [Graphviz](https://graphviz.org/)

---

<div align="center">
  <p>Made with ❤️ and Python</p>
  <p>⭐ Star this repo if you find it helpful!</p>
</div>
