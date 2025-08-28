# Example usage of Lang Graph Customer Support Agent
import asyncio
import json
from langgraph_agent import LangGraphAgent

async def basic_example():
    """Basic usage example"""
    print("=== Basic Example ===")
    
    # Sample customer support request
    input_payload = {
        "customer_name": "Alice Johnson",
        "email": "alice.johnson@example.com",
        "query": "My premium account isn't working properly. I can't access advanced features.",
        "priority": "high",
        "ticket_id": "TKT_ALI_001"
    }
    
    # Initialize the agent
    agent = LangGraphAgent()
    
    print(f"Input: {json.dumps(input_payload, indent=2)}")
    print("\n--- Executing Workflow ---")
    
    # Execute the complete workflow
    result = await agent.execute_workflow(input_payload)
    
    print("\n=== Results ===")
    print(f"Final Status: {result['final_payload']['status']}")
    print(f"Resolution: {result['final_payload']['resolution']}")
    print(f"Stages Executed: {' -> '.join(result['stage_history'])}")
    
    return result

async def billing_inquiry_example():
    """Billing inquiry specific example"""
    print("\n=== Billing Inquiry Example ===")
    
    input_payload = {
        "customer_name": "Robert Smith",
        "email": "robert.smith@company.com", 
        "query": "I was charged $99.99 twice on January 15th for my subscription. Please help resolve this billing error.",
        "priority": "medium",
        "ticket_id": "BILL_RS_002"
    }
    
    agent = LangGraphAgent()
    
    print(f"Billing Query: {input_payload['query']}")
    print("\n--- Processing Billing Issue ---")
    
    result = await agent.execute_workflow(input_payload)
    
    # Show detailed processing for billing
    final_payload = result['final_payload']
    print("\n=== Billing Resolution Details ===")
    print(f"Customer Tier: {final_payload.get('enrichment', {}).get('customer_tier', 'N/A')}")
    print(f"Solution Confidence: {max([sol.get('confidence', 0) for sol in final_payload.get('solution_scores', [{}])])}")
    print(f"Knowledge Base Articles: {len(final_payload.get('knowledge_base', []))}")
    print(f"Resolution: {final_payload['resolution']}")
    
    return result

async def technical_support_example():
    """Technical support example"""
    print("\n=== Technical Support Example ===")
    
    input_payload = {
        "customer_name": "Sarah Chen",
        "email": "sarah.chen@techcorp.com",
        "query": "Our API integration is failing with 500 errors. We're losing data and need immediate assistance.",
        "priority": "critical",
        "ticket_id": "TECH_SC_003"
    }
    
    agent = LangGraphAgent()
    
    print(f"Technical Issue: {input_payload['query']}")
    print("Priority: CRITICAL")
    print("\n--- Processing Technical Issue ---")
    
    result = await agent.execute_workflow(input_payload)
    
    # Show technical-specific processing
    execution_log = result['execution_log']
    print("\n=== Technical Processing Details ===")
    
    # Show DECIDE stage details for technical issues
    decide_stage = next((log for log in execution_log if log["stage"] == "DECIDE"), {})
    if decide_stage:
        abilities_executed = decide_stage.get("abilities_executed", [])
        print(f"Decision Abilities Executed: {len(abilities_executed)}")
        for ability in abilities_executed:
            if ability["ability"] == "solution_evaluation":
                solutions = ability["result"].get("solutions", [])
                max_score = max([sol["score"] for sol in solutions]) if solutions else 0
                print(f"Highest Solution Score: {max_score}/100")
                if max_score < 90:
                    print("⚠️ ESCALATION TRIGGERED - Score below threshold")
    
    final_payload = result['final_payload']
    print(f"Final Status: {final_payload['status']}")
    print(f"API Calls Made: {len(final_payload.get('api_call_results', []))}")
    
    return result

async def escalation_scenario_example():
    """Example that demonstrates escalation scenario"""
    print("\n=== Escalation Scenario Example ===")
    
    input_payload = {
        "customer_name": "David Wilson",
        "email": "david.wilson@enterprise.com",
        "query": "Complex enterprise integration issue requiring specialized knowledge and custom configuration changes.",
        "priority": "high", 
        "ticket_id": "ESC_DW_004"
    }
    
    agent = LangGraphAgent()
    
    print(f"Complex Query: {input_payload['query']}")
    print("\n--- Processing Complex Issue (Likely Escalation) ---")
    
    result = await agent.execute_workflow(input_payload)
    
    # Analyze escalation decision
    final_payload = result['final_payload']
    escalation_info = final_payload.get('escalation', {})
    
    print("\n=== Escalation Analysis ===")
    print(f"Escalation Required: {escalation_info.get('escalate', 'Not determined')}")
    print(f"Escalation Reason: {escalation_info.get('reason', 'N/A')}")
    
    if escalation_info.get('assigned_agent'):
        print(f"Assigned to Agent: {escalation_info['assigned_agent']}")
    else:
        print("Resolved automatically without escalation")
    
    return result

async def multi_stage_analysis():
    """Analyze execution across all stages"""
    print("\n=== Multi-Stage Analysis Example ===")
    
    input_payload = {
        "customer_name": "Emma Rodriguez", 
        "email": "emma.rodriguez@startup.io",
        "query": "Account access issues and billing discrepancies need resolution",
        "priority": "medium",
        "ticket_id": "MULTI_ER_005"
    }
    
    agent = LangGraphAgent()
    result = await agent.execute_workflow(input_payload)
    
    print("=== Stage-by-Stage Analysis ===")
    execution_log = result['execution_log']
    
    for i, stage_log in enumerate(execution_log, 1):
        stage_name = stage_log['stage']
        mode = stage_log['mode']
        abilities_count = len(stage_log['abilities_executed'])
        timestamp = stage_log['timestamp']
        
        print(f"\n{i:2d}. {stage_name} ({mode})")
        print(f"    ⏱️  Executed at: {timestamp}")
        print(f"    🔧 Abilities used: {abilities_count}")
        
        # Show specific ability details for key stages
        if stage_name in ['UNDERSTAND', 'DECIDE', 'CREATE']:
            for ability in stage_log['abilities_executed']:
                ability_name = ability['ability']
                server = ability['server']
                print(f"    📋 {ability_name} via {server} server")
                
                # Show key results
                if ability_name == 'extract_entities' and 'product' in ability['result']:
                    print(f"       Product detected: {ability['result']['product']}")
                elif ability_name == 'solution_evaluation':
                    solutions = ability['result'].get('solutions', [])
                    if solutions:
                        best_score = max(sol['score'] for sol in solutions)
                        print(f"       Best solution score: {best_score}/100")
                elif ability_name == 'response_generation':
                    response_preview = ability['result'].get('response', '')[:50] + "..."
                    print(f"       Response: {response_preview}")
    
    return result

async def mcp_server_routing_demo():
    """Demonstrate MCP server routing"""
    print("\n=== MCP Server Routing Demonstration ===")
    
    agent = LangGraphAgent()
    
    print("📊 MCP Server Mapping:")
    print("COMMON Server - Internal processing abilities:")
    print("  • parse_request_text, normalize_fields, add_flags_calculations")
    print("  • solution_evaluation, response_generation, output_payload")
    print("\nATLAS Server - External integration abilities:")  
    print("  • extract_entities, enrich_records, clarify_question")
    print("  • extract_answer, knowledge_base_search, escalation_decision")
    print("  • update_ticket, close_ticket, execute_api_calls, trigger_notifications")
    
    input_payload = {
        "customer_name": "Michael Thompson",
        "email": "michael.thompson@client.com",
        "query": "Need help with account configuration and API setup",
        "priority": "medium",
        "ticket_id": "MCP_MT_006"
    }
    
    result = await agent.execute_workflow(input_payload)
    
    # Analyze server usage
    execution_log = result['execution_log']
    common_calls = 0
    atlas_calls = 0
    
    print(f"\n=== Server Usage Analysis ===")
    for stage_log in execution_log:
        for ability in stage_log['abilities_executed']:
            server = ability['server']
            if server == 'COMMON':
                common_calls += 1
            elif server == 'ATLAS':
                atlas_calls += 1
    
    print(f"COMMON Server calls: {common_calls}")
    print(f"ATLAS Server calls: {atlas_calls}")
    print(f"Total MCP calls: {common_calls + atlas_calls}")
    
    return result

async def configuration_demo():
    """Demonstrate agent configuration"""
    print("\n=== Agent Configuration Demo ===")
    
    agent = LangGraphAgent()
    config = agent.get_agent_config()
    
    print("🔧 Agent Configuration:")
    print(f"Agent Name: {config['agent_name']}")
    print(f"Agent Type: {config['agent_type']}")
    print(f"Version: {config['version']}")
    
    print(f"\n📋 Input Schema:")
    for field, field_type in config['input_schema'].items():
        print(f"  • {field}: {field_type}")
    
    print(f"\n🏗️ Stages Configuration:")
    for stage in config['stages']:
        mode_emoji = {
            'deterministic': '⚡',
            'non_deterministic': '🎯', 
            'human': '👤'
        }.get(stage['mode'], '❓')
        
        print(f"  {stage['stage_number']:2d}. {mode_emoji} {stage['stage_name']} ({stage['mode']})")
        print(f"      Abilities: {len(stage['abilities'])}")
        
        # Show abilities for key stages
        if stage['stage_name'] in ['DECIDE', 'CREATE', 'DO']:
            for ability in stage['abilities']:
                server_emoji = '🏠' if ability['mcp_server'] == 'COMMON' else '🌐'
                print(f"        {server_emoji} {ability['name']}")

async def main():
    """Run all examples"""
    print("🧩 Lang Graph Customer Support Agent - Examples")
    print("=" * 60)
    
    # Run all example scenarios
    await basic_example()
    await billing_inquiry_example()
    await technical_support_example()
    await escalation_scenario_example()
    await multi_stage_analysis()
    await mcp_server_routing_demo()
    await configuration_demo()
    
    print("\n" + "=" * 60)
    print("✅ All examples completed successfully!")
    print("\n🎯 Key Demonstrations:")
    print("  • 11-stage workflow execution")
    print("  • State persistence across stages")
    print("  • MCP server routing (COMMON vs ATLAS)")
    print("  • Deterministic vs non-deterministic execution")
    print("  • Escalation decision making")
    print("  • Comprehensive logging and monitoring")

if __name__ == "__main__":
    asyncio.run(main())