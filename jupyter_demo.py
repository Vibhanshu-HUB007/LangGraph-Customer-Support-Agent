# Jupyter-compatible demo for LangGraph Customer Support Agent
# This file provides a Jupyter notebook-friendly way to run the agent

import asyncio
from langgraph_agent import LangGraphAgent, run_demo_jupyter

async def main():
    """Main function for Jupyter execution"""
    print("🧩 Lang Graph Customer Support Agent - Jupyter Demo")
    print("=" * 60)
    
    # Run the demo
    result = await run_demo_jupyter()
    
    print("\n" + "=" * 60)
    print("✅ Demo completed successfully!")
    
    return result

# For Jupyter notebooks - use this instead of asyncio.run()
# await main()

if __name__ == "__main__":
    # For regular Python execution
    asyncio.run(main())
