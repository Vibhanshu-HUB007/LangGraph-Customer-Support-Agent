# LangGraph Customer Support Agent

A structured and logical LangGraph Agent implementation for customer support workflows, featuring an 11-stage processing pipeline with MCP server integration.

## Features

- **11-Stage Workflow**: Complete customer support pipeline from intake to completion
- **MCP Server Integration**: Routes abilities between COMMON and ATLAS servers
- **Multiple Execution Modes**: Deterministic, non-deterministic, and human interaction stages
- **State Management**: Persistent state across all workflow stages
- **Escalation Logic**: Automatic escalation based on solution confidence scores
- **Comprehensive Logging**: Detailed execution tracking and monitoring

## Quick Start

### Basic Usage

```python
from langgraph_agent import LangGraphAgent

# Initialize the agent
agent = LangGraphAgent()

# Sample customer support request
input_payload = {
    "customer_name": "John Doe",
    "email": "john.doe@example.com",
    "query": "I have a billing issue with my premium subscription.",
    "priority": "medium",
    "ticket_id": "TKT_001"
}

# Execute the workflow
result = await agent.execute_workflow(input_payload)
print(f"Status: {result['final_payload']['status']}")
print(f"Resolution: {result['final_payload']['resolution']}")
```

### Running Examples

```bash
# Run all example scenarios
python example_usage.py

# Run the basic agent demo
python langgraph_agent.py

# For Jupyter notebooks
python jupyter_demo.py
```

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run the test suite
python test_agent.py
```

## Architecture

### Workflow Stages

1. **INTAKE** - Accept and validate incoming requests
2. **UNDERSTAND** - Parse text and extract entities
3. **PREPARE** - Normalize fields and enrich data
4. **ASK** - Request clarification if needed (human interaction)
5. **WAIT** - Capture customer responses
6. **RETRIEVE** - Search knowledge base and FAQ
7. **DECIDE** - Evaluate solutions and escalation (non-deterministic)
8. **UPDATE** - Modify ticket status and fields
9. **CREATE** - Generate customer response
10. **DO** - Execute API calls and notifications
11. **COMPLETE** - Output final structured payload

### MCP Server Types

- **COMMON Server**: Internal processing abilities (parsing, normalization, scoring)
- **ATLAS Server**: External system integration (entity extraction, knowledge base, notifications)

## Configuration

The agent automatically configures all stages and abilities. You can retrieve the configuration:

```python
agent = LangGraphAgent()
config = agent.get_agent_config()
```

## Input Schema

```json
{
  "customer_name": "string",
  "email": "string", 
  "query": "string",
  "priority": "string",
  "ticket_id": "string"
}
```

## Output Structure

The agent returns a comprehensive result including:

- **final_payload**: Complete resolution with customer response
- **execution_log**: Detailed log of all stage executions
- **stage_history**: Sequence of stages executed

## Jupyter Notebook Compatibility

For Jupyter environments, use the provided `jupyter_demo.py` or call the async function directly:

```python
# In Jupyter notebook
from langgraph_agent import run_demo_jupyter
result = await run_demo_jupyter()
```

## Dependencies

The agent uses only Python standard library modules. Optional dependencies for testing:

```bash
pip install -r requirements.txt
```

## Examples

The `example_usage.py` file contains comprehensive examples including:

- Basic customer support workflow
- Billing inquiry handling
- Technical support scenarios
- Escalation decision making
- Multi-stage analysis
- MCP server routing demonstration

## Issues Resolved

This implementation fixes several issues from the original Jupyter notebook:

1. **AsyncIO Event Loop Conflicts**: Proper handling for both regular Python and Jupyter environments
2. **Import Errors**: Extracted code into proper Python module structure
3. **Missing Dependencies**: Minimal dependency requirements using standard library
4. **Code Duplication**: Clean, single-source implementation
5. **Testing Framework**: Complete test suite with pytest integration

## License

This project is part of the LangGraph ecosystem for structured AI agent workflows.
