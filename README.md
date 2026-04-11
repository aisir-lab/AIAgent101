# AI Agent 101 Workshop

A comprehensive workshop for learning to build AI agents using LangChain and Ollama. This project provides hands-on exercises that progress from basic tool-using agents to advanced enterprise-level AI systems.

## 🚀 Features

- **Progressive Learning**: Three exercises for basic agent development
- **Local AI**: Uses Ollama for running LLMs locally (no API keys required)
- **Real Datasets**: Includes Titanic, Iris, and Boston Housing datasets for practical examples
- **Automated Setup**: Shell script for easy data download and setup

## 📋 Prerequisites

- Python 3.9+
- Ollama installed and running
- Git

### Installing Ollama

```bash
# Install Ollama (Linux)
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama service
ollama serve

# Pull the phi model (in another terminal)
ollama pull phi
```

## 🛠️ Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/aisir-lab/AIAgent101.git
   cd AIAgent101
   ```

2. **Install Python dependencies**:
   ```bash
   pip install langchain langchain-community langchain-experimental duckduckgo-search
   ```

3. **Download datasets**:
   ```bash
   ./download_data.sh
   ```

## 📚 Exercises

### Exercise 01: Hello Agent
**File**: `my-first-agent/exercise_01_hello_agent.py`

Your first LangChain agent! Learn the basics of:
- Creating tools (calculator, year calculator)
- Setting up a ReAct agent with Ollama
- Basic agent interaction

**Run**:
```bash
python my-first-agent/exercise_01_hello_agent.py
```

### Exercise 02: Data Analyst Agent
**File**: `my-first-agent/exercise_02_data_analyst.py`

A data analysis agent that can:
- Load and analyze CSV datasets
- Perform statistical calculations
- Generate insights from data

**Features**:
- Uses PythonAstREPLTool for code execution
- Works with pandas for data manipulation
- Analyzes the Titanic dataset

**Run**:
```bash
python my-first-agent/exercise_02_data_analyst.py
```

### Exercise 03: Web Research Agent
**File**: `my-first-agent/exercise_03_web_research_agent.py`

An agent specialized in web research:
- Searches Wikipedia for information
- Extracts and summarizes facts
- Performs research queries

**Features**:
- Wikipedia integration
- Fact-finding capabilities
- Research automation

**Run**:
```bash
python my-first-agent/exercise_03_web_research_agent.py
```

### Exercise 04: Enterprise AI Agent
**File**: `my-first-agent/exercise_04_enterprise_ai_agent.py`

Advanced enterprise-level agent with multiple capabilities:
- Business intelligence analysis
- File operations
- Strategic planning
- Multi-tool orchestration

**Features**:
- Complex reasoning tasks
- File writing capabilities
- Enterprise use cases

**Run**:
```bash
python my-first-agent/exercise_04_enterprise_ai_agent.py
```

## 📊 Datasets

The workshop includes three datasets in the `data/` folder:

- **titanic.csv**: Passenger survival data from the Titanic disaster (891 records)
- **iris.csv**: Iris flower measurements for classification (150 records)
- **boston_housing.csv**: Boston housing prices for regression (506 records)

These are automatically downloaded using `./download_data.sh`.

## 🔧 Configuration

### Ollama Model

The exercises use the `phi` model by default. You can change this in each exercise file:

```python
llm = Ollama(model="your-preferred-model")
```

Available models can be listed with:
```bash
ollama list
```

### Custom Prompts

Each exercise includes custom prompts optimized for the phi model. You can modify these in the exercise files to work with different models.

## 🐛 Troubleshooting

### Common Issues

1. **Ollama not running**: Make sure `ollama serve` is running in a terminal
2. **Model not found**: Run `ollama pull phi` to download the model
3. **Import errors**: Install missing packages with pip
4. **Data not found**: Run `./download_data.sh` to download datasets

### Model Compatibility

The phi model works well for these exercises, but you can experiment with other models like:
- `mistral`
- `llama2`
- `codellama`

Some advanced exercises may work better with larger models.

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) for the agent framework
- [Ollama](https://ollama.ai/) for local LLM serving
- UCI Machine Learning Repository for datasets
- Kaggle for the Titanic dataset

---

**Happy coding!** 🎉 Build amazing AI agents and explore the possibilities of local AI development.